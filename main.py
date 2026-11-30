"""GUI application: Authentication and Error Detection over two networks."""
from __future__ import annotations

import json
import socket
import struct
import threading
import tkinter as tk
import uuid
from tkinter import messagebox, ttk

from protocol import (
    MAX_MESSAGE_BYTES, ProtocolError, calculate_crc32, create_packet, validate_packet
)

DEFAULT_PORT = 50000
MAX_PACKET_SIZE = 100_000


def send_packet(sock: socket.socket, packet: dict) -> None:
    raw = json.dumps(packet, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if not raw or len(raw) > MAX_PACKET_SIZE:
        raise ValueError("Packet is empty or exceeds the maximum packet size.")
    sock.sendall(struct.pack("!I", len(raw)) + raw)


def recv_exact(sock: socket.socket, length: int) -> bytes:
    parts = []
    remaining = length
    while remaining:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("Connection closed before the full packet arrived.")
        parts.append(chunk)
        remaining -= len(chunk)
    return b"".join(parts)


def receive_packet(sock: socket.socket) -> dict:
    length = struct.unpack("!I", recv_exact(sock, 4))[0]
    if not 1 <= length <= MAX_PACKET_SIZE:
        raise ValueError("Invalid packet length.")
    packet = json.loads(recv_exact(sock, length).decode("utf-8"))
    if not isinstance(packet, dict):
        raise ValueError("Packet must contain a JSON object.")
    return packet


class NetworkAssignmentApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Network Authentication & Error Detection")
        self.root.geometry("940x760")
        self.root.minsize(780, 650)
        self.server: socket.socket | None = None
        self.server_thread: threading.Thread | None = None
        self.session_id = uuid.uuid4().hex
        self.next_sequence = 1
        self.received_sequences: dict[tuple[str, str], int] = {}
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def _build_ui(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        header = ttk.Frame(self.root, padding=16)
        header.pack(fill="x")
        ttk.Label(
            header, text="AUTHENTICATION & ERROR DETECTION SYSTEM",
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w")
        ttk.Label(
            header,
            text="Python GUI  |  TCP/IP  |  HMAC-SHA256  |  CRC32  |  Sequence Numbers  |  UTC Timestamps",
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(5, 0))

        tabs = ttk.Notebook(self.root)
        tabs.pack(fill="both", expand=True, padx=14, pady=(0, 12))
        self.sender_tab = ttk.Frame(tabs, padding=15)
        self.receiver_tab = ttk.Frame(tabs, padding=15)
        tabs.add(self.sender_tab, text="  SENDER  ")
        tabs.add(self.receiver_tab, text="  RECEIVER  ")
        self._build_sender()
        self._build_receiver()

        ttk.Label(
            self.root,
            text="Lab prototype: use only networks and devices you own or are authorized to test.",
            padding=(15, 3)
        ).pack(anchor="w")

    def _build_sender(self) -> None:
        f = self.sender_tab
        ttk.Label(f, text="Send a verified network message", font=("Segoe UI", 13, "bold")).pack(anchor="w")

        grid = ttk.Frame(f)
        grid.pack(fill="x", pady=(12, 4))
        ttk.Label(grid, text="Receiver IP address").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)
        self.receiver_ip = tk.StringVar(value="192.168.1.10")
        ttk.Entry(grid, textvariable=self.receiver_ip, width=28).grid(row=0, column=1, sticky="ew", pady=5)
        ttk.Label(grid, text="TCP port").grid(row=0, column=2, sticky="w", padx=(16, 8), pady=5)
        self.send_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(grid, textvariable=self.send_port, width=10).grid(row=0, column=3, sticky="w", pady=5)
        ttk.Label(grid, text="Sender ID").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)
        self.sender_id = tk.StringVar(value="Student-Sender")
        ttk.Entry(grid, textvariable=self.sender_id).grid(row=1, column=1, sticky="ew", pady=5)
        ttk.Label(grid, text="Sequence number").grid(row=1, column=2, sticky="w", padx=(16, 8), pady=5)
        self.sequence_display = tk.StringVar(value="1")
        ttk.Entry(grid, textvariable=self.sequence_display, state="readonly", width=10).grid(row=1, column=3, sticky="w", pady=5)
        grid.columnconfigure(1, weight=1)

        ttk.Label(f, text="Message").pack(anchor="w", pady=(10, 4))
        self.message_box = tk.Text(f, height=7, wrap="word", font=("Segoe UI", 10))
        self.message_box.pack(fill="both", expand=True)

        ttk.Label(f, text="Shared authentication secret (same secret on receiver; minimum 12 characters)").pack(anchor="w", pady=(10, 4))
        self.sender_secret = tk.StringVar()
        ttk.Entry(f, textvariable=self.sender_secret, show="*").pack(fill="x")

        ttk.Button(f, text="Calculate CRC32 and Authenticate + Send", command=self.send_message).pack(anchor="e", pady=12)
        self.sender_crc = tk.StringVar(value="CRC32: waiting for message")
        ttk.Label(f, textvariable=self.sender_crc, wraplength=800).pack(anchor="w")
        self.sender_status = tk.StringVar(value="Enter destination, message and shared secret.")
        ttk.Label(f, textvariable=self.sender_status, wraplength=800).pack(anchor="w", pady=(5, 0))
        ttk.Label(
            f, text=f"Session ID: {self.session_id}", foreground="#555555"
        ).pack(anchor="w", pady=(8, 0))

    def _build_receiver(self) -> None:
        f = self.receiver_tab
        ttk.Label(f, text="Receive, authenticate and detect errors", font=("Segoe UI", 13, "bold")).pack(anchor="w")

        row = ttk.Frame(f)
        row.pack(fill="x", pady=(12, 6))
        ttk.Label(row, text="Listening TCP port").pack(side="left")
        self.listen_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(row, textvariable=self.listen_port, width=10).pack(side="left", padx=8)
        self.listen_button = ttk.Button(row, text="Start Listening", command=self.start_server)
        self.listen_button.pack(side="left")
        self.receiver_status = tk.StringVar(value="Server stopped.")
        ttk.Label(f, textvariable=self.receiver_status, wraplength=820).pack(anchor="w", pady=(4, 8))

        ttk.Label(f, text="Shared authentication secret").pack(anchor="w", pady=(5, 4))
        self.receiver_secret = tk.StringVar()
        ttk.Entry(f, textvariable=self.receiver_secret, show="*").pack(fill="x")
        ttk.Label(
            f, text="Enter the same secret used by the sender. It is never transmitted.",
            foreground="#555555"
        ).pack(anchor="w", pady=(3, 8))

        ttk.Label(f, text="Received message and verification results").pack(anchor="w", pady=(6, 4))
        self.receive_log = tk.Text(f, height=19, wrap="word", font=("Consolas", 9), state="disabled")
        self.receive_log.pack(fill="both", expand=True)

    def send_message(self) -> None:
        message = self.message_box.get("1.0", "end-1c")
        secret = self.sender_secret.get()
        host = self.receiver_ip.get().strip()
        sender_id = self.sender_id.get().strip()
        try:
            port = int(self.send_port.get())
            if not host:
                raise ProtocolError("Receiver IP address is required.")
            if not 1 <= port <= 65535:
                raise ProtocolError("TCP port must be between 1 and 65535.")
            if len(secret) < 12:
                raise ProtocolError("Shared secret must contain at least 12 characters.")
            if not sender_id:
                raise ProtocolError("Sender ID is required.")

            packet = create_packet(
                message, secret, sender_id, self.next_sequence, self.session_id
            )
            self.sender_crc.set(f"CRC32 code: {packet['crc32']}")
            with socket.create_connection((host, port), timeout=10) as sock:
                send_packet(sock, packet)

            sent_sequence = self.next_sequence
            self.next_sequence += 1
            self.sequence_display.set(str(self.next_sequence))
            self.sender_status.set(
                f"Sent successfully. Sequence number {sent_sequence}; "
                f"timestamp {packet['timestamp_utc']}."
            )
            messagebox.showinfo("Message sent", f"Message {sent_sequence} sent with CRC32 and HMAC-SHA256.")
        except (ValueError, OSError, ConnectionError) as exc:
            self.sender_status.set(f"Send failed: {exc}")
            messagebox.showerror("Sender error", str(exc))

    def start_server(self) -> None:
        if self.server is not None:
            return
        try:
            port = int(self.listen_port.get())
            if not 1 <= port <= 65535:
                raise ValueError("TCP port must be between 1 and 65535.")
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(("0.0.0.0", port))
            server.listen(10)
            server.settimeout(1.0)
            self.server = server
            self.listen_button.configure(state="disabled")
            self.receiver_status.set(f"Listening on all IPv4 interfaces, TCP port {port}.")
            self.server_thread = threading.Thread(target=self._server_loop, daemon=True)
            self.server_thread.start()
        except (ValueError, OSError) as exc:
            messagebox.showerror("Receiver error", str(exc))

    def _server_loop(self) -> None:
        while self.server is not None:
            try:
                conn, address = self.server.accept()
                with conn:
                    conn.settimeout(10)
                    packet = receive_packet(conn)
                self.root.after(0, self._process_packet, packet, address[0])
            except socket.timeout:
                continue
            except OSError:
                break
            except Exception as exc:
                self.root.after(0, self._append_log, f"REJECTED PACKET: {exc}\n{'-' * 65}\n")

    def _process_packet(self, packet: dict, sender_ip: str) -> None:
        sender = packet.get("sender_id", "unknown")
        session = packet.get("session_id", "unknown")
        key = (str(sender), str(session))
        expected = self.received_sequences.get(key, 0) + 1
        try:
            result = validate_packet(packet, self.receiver_secret.get(), expected)
            self.received_sequences[key] = result["sequence_number"]
            record = (
                f"STATUS: ACCEPTED  |  HMAC AUTHENTICATION: {result['hmac_status']}\n"
                f"CRC32 ERROR DETECTION: {result['crc_status']}\n"
                f"SENDER ID: {result['sender_id']}  |  SOURCE IP: {sender_ip}\n"
                f"SESSION ID: {result['session_id']}\n"
                f"SEQUENCE NUMBER: {result['sequence_number']}\n"
                f"SEQUENCE GAP: {result['missing_before']} missing message(s) before this packet\n"
                f"TIMESTAMP (UTC): {result['timestamp_utc']}\n"
                f"ERROR DETECTION CODE (CRC32): {result['crc32']}\n"
                f"RECEIVED MESSAGE: {result['message']}\n"
                f"{'-' * 75}\n"
            )
            self.receiver_status.set(
                f"Accepted message {result['sequence_number']} from {sender} ({sender_ip}); "
                f"sequence gap: {result['missing_before']}."
            )
            self._append_log(record)
        except ProtocolError as exc:
            self.receiver_status.set(f"Rejected message from {sender_ip}: {exc}")
            self._append_log(
                f"STATUS: REJECTED  |  SOURCE IP: {sender_ip}\n"
                f"REASON: {exc}\n{'-' * 75}\n"
            )

    def _append_log(self, text: str) -> None:
        self.receive_log.configure(state="normal")
        self.receive_log.insert("end", text)
        self.receive_log.see("end")
        self.receive_log.configure(state="disabled")

    def close(self) -> None:
        if self.server is not None:
            try:
                self.server.close()
            except OSError:
                pass
            self.server = None
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = NetworkAssignmentApp(window)
    window.mainloop()
