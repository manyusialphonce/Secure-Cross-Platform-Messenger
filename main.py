"""
Secure Cross-Platform Messenger
Python GUI + TCP sockets + AES-256-GCM authenticated encryption.

Run on both computers:
- Receiver: start listening.
- Sender: enter receiver IP, shared password, and message; then send.
Both computers need Python and the cryptography package installed.
"""

import base64
import json
import socket
import struct
import threading
import tkinter as tk
from tkinter import ttk, messagebox

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

DEFAULT_PORT = 50000
MAX_PACKET_SIZE = 1_000_000
PBKDF2_ITERATIONS = 600_000
SALT_LENGTH = 16
NONCE_LENGTH = 12


def derive_key(password: str, salt: bytes) -> bytes:
    """Derive a 256-bit AES key from the shared password and random salt."""
    if len(password) < 8:
        raise ValueError("Use a shared password of at least 8 characters.")
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=PBKDF2_ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt_message(plaintext: str, password: str) -> dict:
    """Encrypt UTF-8 text with AES-256-GCM and return transport-safe fields."""
    if not plaintext:
        raise ValueError("Message cannot be empty.")
    salt = AESGCM.generate_key(bit_length=128)  # 16 cryptographically random bytes
    nonce = __import__("os").urandom(NONCE_LENGTH)
    key = derive_key(password, salt)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext.encode("utf-8"), None)
    return {
        "version": 1,
        "algorithm": "AES-256-GCM",
        "kdf": "PBKDF2-HMAC-SHA256",
        "iterations": PBKDF2_ITERATIONS,
        "salt": base64.b64encode(salt).decode("ascii"),
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }


def decrypt_message(payload: dict, password: str) -> str:
    """Authenticate and decrypt the received encrypted payload."""
    try:
        if payload.get("version") != 1 or payload.get("algorithm") != "AES-256-GCM":
            raise ValueError("Unsupported message format or encryption algorithm.")
        salt = base64.b64decode(payload["salt"], validate=True)
        nonce = base64.b64decode(payload["nonce"], validate=True)
        ciphertext = base64.b64decode(payload["ciphertext"], validate=True)
        if len(salt) != SALT_LENGTH or len(nonce) != NONCE_LENGTH:
            raise ValueError("Invalid salt or nonce length.")
        key = derive_key(password, salt)
        plaintext = AESGCM(key).decrypt(nonce, ciphertext, None)
        return plaintext.decode("utf-8")
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Invalid encrypted message: {exc}") from exc
    except Exception as exc:
        # cryptography raises InvalidTag for a wrong key or modified ciphertext.
        raise ValueError("Decryption/authentication failed. Check the password or message integrity.") from exc


def send_packet(sock: socket.socket, payload: dict) -> None:
    """Send one JSON packet preceded by a 4-byte network-order length."""
    raw = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    if not raw or len(raw) > MAX_PACKET_SIZE:
        raise ValueError("Packet is empty or exceeds the maximum size.")
    sock.sendall(struct.pack("!I", len(raw)) + raw)


def recv_exact(sock: socket.socket, size: int) -> bytes:
    chunks = []
    remaining = size
    while remaining:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("Connection closed before the full packet arrived.")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def receive_packet(sock: socket.socket) -> dict:
    header = recv_exact(sock, 4)
    size = struct.unpack("!I", header)[0]
    if size < 1 or size > MAX_PACKET_SIZE:
        raise ValueError("Invalid packet length.")
    data = recv_exact(sock, size)
    payload = json.loads(data.decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Invalid packet structure.")
    return payload


class MessengerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Messenger | AES-256-GCM")
        self.root.geometry("820x700")
        self.root.minsize(700, 600)
        self.server = None
        self.server_thread = None
        self.latest_payload = None
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        header = ttk.Frame(self.root, padding=(18, 14))
        header.pack(fill="x")
        ttk.Label(header, text="SECURE CROSS-PLATFORM MESSENGER",
                  font=("Segoe UI", 17, "bold")).pack(anchor="w")
        ttk.Label(header, text="Python GUI  |  TCP/IP  |  AES-256-GCM authenticated encryption",
                  font=("Segoe UI", 9)).pack(anchor="w", pady=(4, 0))

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        self.sender_tab = ttk.Frame(self.tabs, padding=16)
        self.receiver_tab = ttk.Frame(self.tabs, padding=16)
        self.tabs.add(self.sender_tab, text="  Sender  ")
        self.tabs.add(self.receiver_tab, text="  Receiver  ")
        self._build_sender()
        self._build_receiver()

        footer = ttk.Label(self.root,
            text="Educational demonstration. Use only on networks you own or are authorized to test.",
            padding=(16, 4))
        footer.pack(anchor="w")

    def _build_sender(self):
        f = self.sender_tab
        ttk.Label(f, text="Send an encrypted message",
                  font=("Segoe UI", 13, "bold")).pack(anchor="w")

        ttk.Label(f, text="Receiver IP address").pack(anchor="w", pady=(14, 4))
        self.receiver_ip = tk.StringVar(value="192.168.1.10")
        ttk.Entry(f, textvariable=self.receiver_ip).pack(fill="x")

        ttk.Label(f, text=f"Receiver TCP port (default {DEFAULT_PORT})").pack(anchor="w", pady=(10, 4))
        self.send_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(f, textvariable=self.send_port).pack(fill="x")

        ttk.Label(f, text="Message to send").pack(anchor="w", pady=(12, 4))
        self.message_box = tk.Text(f, height=8, wrap="word", font=("Segoe UI", 10))
        self.message_box.pack(fill="both", expand=True)

        ttk.Label(f, text="Shared password (same password on receiver)").pack(anchor="w", pady=(12, 4))
        self.send_password = tk.StringVar()
        ttk.Entry(f, textvariable=self.send_password, show="*").pack(fill="x")

        ttk.Button(f, text="Encrypt and Send", command=self.send_message).pack(anchor="e", pady=14)
        self.send_status = tk.StringVar(value="Enter receiver IP, message and shared password.")
        ttk.Label(f, textvariable=self.send_status, wraplength=700).pack(anchor="w")

    def _build_receiver(self):
        f = self.receiver_tab
        ttk.Label(f, text="Receive and decrypt a message",
                  font=("Segoe UI", 13, "bold")).pack(anchor="w")

        ttk.Label(f, text=f"Listening TCP port (default {DEFAULT_PORT})").pack(anchor="w", pady=(14, 4))
        self.listen_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(f, textvariable=self.listen_port).pack(fill="x")

        self.listen_button = ttk.Button(f, text="Start Listening", command=self.start_server)
        self.listen_button.pack(anchor="w", pady=10)
        self.receive_status = tk.StringVar(value="Server is stopped.")
        ttk.Label(f, textvariable=self.receive_status, wraplength=700).pack(anchor="w")

        ttk.Label(f, text="Received encrypted packet (Base64 ciphertext)").pack(anchor="w", pady=(14, 4))
        self.cipher_box = tk.Text(f, height=7, wrap="word", font=("Consolas", 9), state="disabled")
        self.cipher_box.pack(fill="both", expand=True)

        ttk.Label(f, text="Shared password").pack(anchor="w", pady=(12, 4))
        self.receive_password = tk.StringVar()
        ttk.Entry(f, textvariable=self.receive_password, show="*").pack(fill="x")
        ttk.Button(f, text="Authenticate and Decrypt", command=self.decrypt_received).pack(anchor="e", pady=12)

        ttk.Label(f, text="Decrypted original message").pack(anchor="w", pady=(2, 4))
        self.plain_box = tk.Text(f, height=5, wrap="word", font=("Segoe UI", 10), state="disabled")
        self.plain_box.pack(fill="both", expand=True)

    def send_message(self):
        message = self.message_box.get("1.0", "end-1c")
        password = self.send_password.get()
        host = self.receiver_ip.get().strip()
        try:
            if not message.strip():
                raise ValueError("Please enter a message.")
            if len(password) < 8:
                raise ValueError("Shared password must contain at least 8 characters.")
            port = int(self.send_port.get())
            if not 1 <= port <= 65535:
                raise ValueError("Port must be between 1 and 65535.")

            payload = encrypt_message(message, password)
            with socket.create_connection((host, port), timeout=10) as sock:
                send_packet(sock, payload)
            self.send_status.set("Encrypted packet sent successfully.")
            messagebox.showinfo("Sent", "The encrypted message was sent.")
        except (ValueError, OSError, ConnectionError) as exc:
            self.send_status.set(f"Send failed: {exc}")
            messagebox.showerror("Send error", str(exc))

    def start_server(self):
        if self.server is not None:
            return
        try:
            port = int(self.listen_port.get())
            if not 1 <= port <= 65535:
                raise ValueError("Port must be between 1 and 65535.")
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("0.0.0.0", port))
            server.listen(5)
            self.server = server
            self.listen_button.configure(state="disabled")
            self.receive_status.set(f"Listening on TCP port {port}. Waiting for a sender...")
            self.server_thread = threading.Thread(target=self._server_loop, daemon=True)
            self.server_thread.start()
        except (ValueError, OSError) as exc:
            messagebox.showerror("Receiver error", str(exc))

    def _server_loop(self):
        while self.server is not None:
            try:
                conn, address = self.server.accept()
                with conn:
                    conn.settimeout(15)
                    payload = receive_packet(conn)
                self.root.after(0, self._display_payload, payload, address[0])
            except OSError:
                break
            except Exception as exc:
                self.root.after(0, self.receive_status.set, f"Receive error: {exc}")

    def _display_payload(self, payload, sender_ip):
        required = {"version", "algorithm", "kdf", "iterations", "salt", "nonce", "ciphertext"}
        if not required.issubset(payload):
            self.receive_status.set("Rejected packet: required encryption fields are missing.")
            return
        self.latest_payload = payload
        self.cipher_box.configure(state="normal")
        self.cipher_box.delete("1.0", "end")
        self.cipher_box.insert("1.0", payload["ciphertext"])
        self.cipher_box.configure(state="disabled")
        self.receive_status.set(f"Encrypted message received from {sender_ip}. Enter the shared password.")

    def decrypt_received(self):
        if self.latest_payload is None:
            messagebox.showwarning("No message", "Start listening and receive a message first.")
            return
        try:
            plaintext = decrypt_message(self.latest_payload, self.receive_password.get())
            self.plain_box.configure(state="normal")
            self.plain_box.delete("1.0", "end")
            self.plain_box.insert("1.0", plaintext)
            self.plain_box.configure(state="disabled")
            self.receive_status.set("Decryption and authentication successful.")
        except ValueError as exc:
            self.plain_box.configure(state="normal")
            self.plain_box.delete("1.0", "end")
            self.plain_box.configure(state="disabled")
            messagebox.showerror("Decryption failed", str(exc))

    def close(self):
        if self.server is not None:
            try:
                self.server.close()
            except OSError:
                pass
            self.server = None
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = MessengerApp(root)
    root.mainloop()
