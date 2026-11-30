"""Protocol helpers for the Authentication and Error Detection assignment.

Uses only Python's standard library.
CRC32 detects accidental transmission errors; HMAC-SHA256 authenticates
the sender's shared-secret possession and protects message integrity.
Neither mechanism encrypts the message body.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import zlib
from datetime import datetime, timezone
from typing import Any

PROTOCOL_VERSION = 1
PBKDF2_ITERATIONS = 300_000
SALT_BYTES = 16
MAX_MESSAGE_BYTES = 64_000
MAX_CLOCK_SKEW_SECONDS = 300


class ProtocolError(ValueError):
    """Raised when a received packet fails protocol validation."""


def utc_timestamp() -> str:
    """Return an ISO-8601 UTC timestamp with millisecond precision."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _canonical_bytes(data: dict[str, Any]) -> bytes:
    return json.dumps(
        data, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _derive_auth_key(secret: str, salt: bytes) -> bytes:
    if not isinstance(secret, str) or len(secret) < 12:
        raise ProtocolError("Shared secret must contain at least 12 characters.")
    return hashlib.pbkdf2_hmac(
        "sha256", secret.encode("utf-8"), salt, PBKDF2_ITERATIONS, dklen=32
    )


def calculate_crc32(message: str) -> str:
    """Calculate an 8-character hexadecimal CRC32 for UTF-8 message bytes."""
    raw = message.encode("utf-8")
    return f"{zlib.crc32(raw) & 0xFFFFFFFF:08x}"


def create_packet(
    message: str,
    shared_secret: str,
    sender_id: str,
    sequence_number: int,
    session_id: str,
) -> dict[str, Any]:
    """Build a timestamped, CRC-protected and HMAC-authenticated packet."""
    if not isinstance(message, str) or not message:
        raise ProtocolError("Message cannot be empty.")
    message_bytes = message.encode("utf-8")
    if len(message_bytes) > MAX_MESSAGE_BYTES:
        raise ProtocolError("Message exceeds the 64 KB limit.")
    if not sender_id.strip():
        raise ProtocolError("Sender ID cannot be empty.")
    if not isinstance(sequence_number, int) or sequence_number < 1:
        raise ProtocolError("Sequence number must be a positive integer.")
    if not session_id:
        raise ProtocolError("Session ID is required.")

    salt = secrets.token_bytes(SALT_BYTES)
    packet: dict[str, Any] = {
        "version": PROTOCOL_VERSION,
        "sender_id": sender_id.strip(),
        "session_id": session_id,
        "sequence_number": sequence_number,
        "timestamp_utc": utc_timestamp(),
        "message": message,
        "crc32": calculate_crc32(message),
        "kdf": "PBKDF2-HMAC-SHA256",
        "kdf_iterations": PBKDF2_ITERATIONS,
        "salt": base64.b64encode(salt).decode("ascii"),
    }
    key = _derive_auth_key(shared_secret, salt)
    packet["hmac_sha256"] = hmac.new(
        key, _canonical_bytes(packet), hashlib.sha256
    ).hexdigest()
    return packet


def validate_packet(
    packet: dict[str, Any],
    shared_secret: str,
    expected_sequence: int,
    now: datetime | None = None,
    max_clock_skew_seconds: int = MAX_CLOCK_SKEW_SECONDS,
) -> dict[str, Any]:
    """Validate structure, CRC, HMAC, timestamp and exact sequence order."""
    if not isinstance(packet, dict):
        raise ProtocolError("Packet must be a JSON object.")

    required = {
        "version", "sender_id", "session_id", "sequence_number",
        "timestamp_utc", "message", "crc32", "kdf",
        "kdf_iterations", "salt", "hmac_sha256",
    }
    if not required.issubset(packet):
        raise ProtocolError("Packet is missing required fields.")
    if packet["version"] != PROTOCOL_VERSION:
        raise ProtocolError("Unsupported protocol version.")
    if packet["kdf"] != "PBKDF2-HMAC-SHA256" or packet["kdf_iterations"] != PBKDF2_ITERATIONS:
        raise ProtocolError("Unsupported key-derivation parameters.")

    sender_id = packet["sender_id"]
    session_id = packet["session_id"]
    sequence = packet["sequence_number"]
    message = packet["message"]
    if not isinstance(sender_id, str) or not sender_id.strip():
        raise ProtocolError("Invalid sender ID.")
    if not isinstance(session_id, str) or not session_id:
        raise ProtocolError("Invalid session ID.")
    if not isinstance(sequence, int) or isinstance(sequence, bool) or sequence < 1:
        raise ProtocolError("Invalid sequence number.")
    if sequence < expected_sequence:
        raise ProtocolError(
            f"Sequence replay/out-of-order error: expected at least {expected_sequence}, received {sequence}."
        )
    missing_before = sequence - expected_sequence
    if not isinstance(message, str) or not message:
        raise ProtocolError("Invalid or empty message.")
    if len(message.encode("utf-8")) > MAX_MESSAGE_BYTES:
        raise ProtocolError("Message exceeds the 64 KB limit.")

    # Error detection: compare CRC32 calculated at receiver with sender's code.
    calculated_crc = calculate_crc32(message)
    supplied_crc = packet["crc32"]
    if not isinstance(supplied_crc, str) or not hmac.compare_digest(
        calculated_crc, supplied_crc.lower()
    ):
        raise ProtocolError(
            f"CRC32 mismatch: received {supplied_crc}, calculated {calculated_crc}."
        )

    # Parse and check timestamp freshness (also displayed in the receiver GUI).
    try:
        timestamp = datetime.fromisoformat(packet["timestamp_utc"])
        if timestamp.tzinfo is None:
            raise ValueError("Timestamp has no timezone.")
        timestamp = timestamp.astimezone(timezone.utc)
    except (TypeError, ValueError) as exc:
        raise ProtocolError("Invalid ISO-8601 timestamp.") from exc

    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    age = abs((current.astimezone(timezone.utc) - timestamp).total_seconds())
    if age > max_clock_skew_seconds:
        raise ProtocolError(
            f"Timestamp outside allowed window ({max_clock_skew_seconds} seconds)."
        )

    # Authentication and message integrity: verify the HMAC with constant-time compare.
    try:
        salt = base64.b64decode(packet["salt"], validate=True)
    except (TypeError, ValueError) as exc:
        raise ProtocolError("Invalid authentication salt.") from exc
    if len(salt) != SALT_BYTES:
        raise ProtocolError("Invalid authentication salt length.")

    supplied_mac = packet["hmac_sha256"]
    if not isinstance(supplied_mac, str):
        raise ProtocolError("Invalid HMAC field.")
    signed_fields = {key: value for key, value in packet.items() if key != "hmac_sha256"}
    key = _derive_auth_key(shared_secret, salt)
    calculated_mac = hmac.new(
        key, _canonical_bytes(signed_fields), hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(calculated_mac, supplied_mac.lower()):
        raise ProtocolError("Authentication failed: invalid shared secret or modified packet.")

    return {
        "sender_id": sender_id,
        "session_id": session_id,
        "sequence_number": sequence,
        "missing_before": missing_before,
        "timestamp_utc": packet["timestamp_utc"],
        "message": message,
        "crc32": calculated_crc,
        "hmac_status": "VALID",
        "crc_status": "VALID",
    }
