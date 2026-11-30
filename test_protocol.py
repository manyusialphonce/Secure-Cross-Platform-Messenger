import unittest
from datetime import datetime, timedelta, timezone

from protocol import (
    ProtocolError, calculate_crc32, create_packet, validate_packet
)


class NetworkProtocolTests(unittest.TestCase):
    def setUp(self):
        self.secret = "ClassroomSharedSecret2026!"
        self.packet = create_packet(
            "CYBER CLASS NETWORK TEST 123",
            self.secret,
            "Sender-A",
            1,
            "test-session"
        )

    def test_valid_packet_authenticates_and_returns_required_fields(self):
        result = validate_packet(self.packet, self.secret, expected_sequence=1)
        self.assertEqual(result["message"], "CYBER CLASS NETWORK TEST 123")
        self.assertEqual(result["sequence_number"], 1)
        self.assertEqual(result["hmac_status"], "VALID")
        self.assertEqual(result["crc_status"], "VALID")
        self.assertIn("T", result["timestamp_utc"])

    def test_crc32_is_deterministic(self):
        self.assertEqual(calculate_crc32("hello"), calculate_crc32("hello"))
        self.assertNotEqual(calculate_crc32("hello"), calculate_crc32("Hello"))

    def test_wrong_shared_secret_is_rejected(self):
        with self.assertRaisesRegex(ProtocolError, "Authentication failed"):
            validate_packet(self.packet, "DifferentSecret2026!", expected_sequence=1)

    def test_message_modification_fails_crc(self):
        changed = dict(self.packet)
        changed["message"] = "ALTERED NETWORK MESSAGE"
        with self.assertRaisesRegex(ProtocolError, "CRC32 mismatch"):
            validate_packet(changed, self.secret, expected_sequence=1)

    def test_metadata_modification_fails_hmac(self):
        changed = dict(self.packet)
        changed["sender_id"] = "Impersonator"
        with self.assertRaisesRegex(ProtocolError, "Authentication failed"):
            validate_packet(changed, self.secret, expected_sequence=1)

    def test_wrong_sequence_is_rejected(self):
        with self.assertRaisesRegex(ProtocolError, "Sequence error"):
            validate_packet(self.packet, self.secret, expected_sequence=2)

    def test_sequence_gap_is_detected_and_reported(self):
        skipped = create_packet(
            "Message after a missing sequence",
            self.secret,
            "Sender-A",
            3,
            "test-session"
        )
        result = validate_packet(skipped, self.secret, expected_sequence=2)
        self.assertEqual(result["sequence_number"], 3)
        self.assertEqual(result["missing_before"], 1)

    def test_duplicate_or_old_sequence_is_rejected(self):
        with self.assertRaisesRegex(ProtocolError, "replay/out-of-order"):
            validate_packet(self.packet, self.secret, expected_sequence=2)

    def test_stale_timestamp_is_rejected(self):
        old = dict(self.packet)
        old["timestamp_utc"] = (datetime.now(timezone.utc) - timedelta(minutes=20)).isoformat()
        with self.assertRaisesRegex(ProtocolError, "Timestamp outside"):
            validate_packet(old, self.secret, expected_sequence=1)

    def test_empty_message_is_rejected_at_sender(self):
        with self.assertRaises(ProtocolError):
            create_packet("", self.secret, "Sender-A", 1, "test-session")

    def test_short_secret_is_rejected(self):
        with self.assertRaises(ProtocolError):
            create_packet("hello", "short", "Sender-A", 1, "test-session")

    def test_unicode_message_round_trip(self):
        message = "Habari Tanzania 🇹🇿 — ujumbe wa majaribio"
        packet = create_packet(message, self.secret, "Sender-A", 1, "unicode-session")
        result = validate_packet(packet, self.secret, expected_sequence=1)
        self.assertEqual(result["message"], message)


if __name__ == "__main__":
    unittest.main(verbosity=2)
