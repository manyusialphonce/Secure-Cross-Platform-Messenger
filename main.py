"""GUI application: Authentication and Error Detection over two networks."""
from __future__ import annotations

import json
import socket
import struct
import threading
import tkinter as tk
import uuid
from tkinter import messagebox, ttk

from protocol import ProtocolError, create_packet, validate_packet

DEFAULT_PORT = 50000
MAX_PACKET_SIZE = 100_000

# Simple visual theme: navy, blue and a light neutral background.
NAVY = "#142B4A"
BLUE = "#1769AA"
BLUE_DARK = "#105487"
BG = "#F3F6FA"
WHITE = "#FFFFFF"
TEXT = "#1D2939"
MUTED = "#667085"
BORDER = "#DCE3EC"
GREEN = "#16834A"
RED = "#C0392B"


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
        self.root.title("Network Security System | Authentication & Error Detection")
        self.root.geometry("1000x780")
        self.root.minsize(820, 680)
        self.root.configure(bg=BG)

        self.server: socket.socket | None = None
        self.server_thread: threading.Thread | None = None
        self.session_id = uuid.uuid4().hex
        self.next_sequence = 1
        self.received_sequences: dict[tuple[str, str], int] = {}

        self._configure_styles()
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def _configure_styles(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("App.TFrame", background=BG)
        style.configure("Card.TFrame", background=WHITE, relief="flat")
        style.configure(
            "Title.TLabel", background=WHITE, foreground=NAVY,
            font=("Segoe UI", 14, "bold")
        )
        style.configure(
            "Section.TLabel", background=WHITE, foreground=TEXT,
            font=("Segoe UI", 10, "bold")
        )
        style.configure(
            "Body.TLabel", background=WHITE, foreground=TEXT,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Muted.TLabel", background=WHITE, foreground=MUTED,
            font=("Segoe UI", 9)
        )
        style.configure(
            "Status.TLabel", background=WHITE, foreground=BLUE,
            font=("Segoe UI", 9, "bold")
        )
        style.configure(
            "Primary.TButton", font=("Segoe UI", 10, "bold"),
            padding=(14, 9), background=BLUE, foreground=WHITE
        )
        style.map(
            "Primary.TButton",
            background=[("active", BLUE_DARK), ("disabled", "#AAB8C7")],
            foreground=[("disabled", WHITE)]
        )
        style.configure(
            "TNotebook", background=BG, borderwidth=0, tabmargins=(0, 5, 0, 0)
        )
        style.configure(
            "TNotebook.Tab", font=("Segoe UI", 10, "bold"),
            padding=(22, 10), background="#E7EDF4", foreground=NAVY
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", WHITE)],
            foreground=[("selected", BLUE)]
        )
        style.configure("TEntry", padding=7, font=("Segoe UI", 10))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TFrame", background=BG)

    def _build_ui(self) -> None:
        header = tk.Frame(self.root, bg=NAVY, padx=24, pady=18)
        header.pack(fill="x")

        tk.Label(
            header, text="NETWORK SECURITY SYSTEM",
            bg=NAVY, fg=WHITE, font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")
        tk.Label(
            header,
            text="Authentication  •  Error Detection  •  TCP/IP Communication",
            bg=NAVY, fg="#D5E3F2", font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(5, 0))

        content = ttk.Frame(self.root, style="App.TFrame", padding=(18, 12, 18, 8))
        content.pack(fill="both", expand=True)

        tabs = ttk.Notebook(content)
        tabs.pack(fill="both", expand=True)
        self.sender_tab = ttk.Frame(tabs, style="App.TFrame", padding=12)
        self.receiver_tab = ttk.Frame(tabs, style="App.TFrame", padding=12)
        tabs.add(self.sender_tab, text="SENDER")
        tabs.add(self.receiver_tab, text="RECEIVER")

        self._build_sender()
        self._build_receiver()

        footer = tk.Frame(self.root, bg=BG, padx=20, pady=8)
        footer.pack(fill="x")
        tk.Label(
            footer,
            text="ACADEMIC NETWORK LAB  |  Use only devices and networks you are authorized to test.",
            bg=BG, fg=MUTED, font=("Segoe UI", 8)
        ).pack(anchor="w")

    def _card(self, parent: ttk.Frame, padding: int = 18) -> ttk.Frame:
        card = ttk.Frame(parent, style="Card.TFrame", padding=padding)
        card.pack(fill="both", expand=True)
        return card

    def _build_sender(self) -> None:
        card = self._card(self.sender_tab)

        ttk.Label(
            card, text="Send a verified message", style="Title.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            card, text="Enter the receiver details and message below.",
            style="Muted.TLabel"
        ).pack(anchor="w", pady=(4, 16))

        grid = ttk.Frame(card, style="Card.TFrame")
        grid.pack(fill="x")
        ttk.Label(grid, text="Receiver IP address", style="Body.TLabel").grid(
            row=0, column=0, sticky="w", padx=(0, 10), pady=7
        )
        self.receiver_ip = tk.StringVar(value="192.168.1.10")
        ttk.Entry(grid, textvariable=self.receiver_ip, width=28).grid(
            row=0, column=1, sticky="ew", pady=7
        )
        ttk.Label(grid, text="TCP port", style="Body.TLabel").grid(
            row=0, column=2, sticky="w", padx=(18, 10), pady=7
        )
        self.send_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(grid, textvariable=self.send_port, width=10).grid(
            row=0, column=3, sticky="w", pady=7
        )

        ttk.Label(grid, text="Sender ID", style="Body.TLabel").grid(
            row=1, column=0, sticky="w", padx=(0, 10), pady=7
        )
        self.sender_id = tk.StringVar(value="Student-Sender")
        ttk.Entry(grid, textvariable=self.sender_id).grid(
            row=1, column=1, sticky="ew", pady=7
        )
        ttk.Label(grid, text="Next sequence number", style="Body.TLabel").grid(
            row=1, column=2, sticky="w", padx=(18, 10), pady=7
        )
        self.sequence_display = tk.StringVar(value="1")
        ttk.Entry(
            grid, textvariable=self.sequence_display, state="readonly", width=10
        ).grid(row=1, column=3, sticky="w", pady=7)
        grid.columnconfigure(1, weight=1)

        ttk.Label(card, text="Message", style="Section.TLabel").pack(
            anchor="w", pady=(16, 6)
        )
        self.message_box = tk.Text(
            card, height=6, wrap="word", font=("Segoe UI", 10),
            bg="#FBFCFE", fg=TEXT, insertbackground=TEXT,
            relief="solid", bd=1, highlightthickness=1,
            highlightbackground=BORDER, highlightcolor=BLUE, padx=10, pady=9
        )
        self.message_box.pack(fill="both", expand=True)

        ttk.Label(
            card, text="Shared authentication secret (minimum 12 characters)",
            style="Section.TLabel"
        ).pack(anchor="w", pady=(16, 6))
        self.sender_secret = tk.StringVar()
        ttk.Entry(card, textvariable=self.sender_secret, show="*").pack(fill="x")

        ttk.Button(
            card, text="CALCULATE CRC32  AND  AUTHENTICATE + SEND",
            style="Primary.TButton", command=self.send_message
        ).pack(anchor="e", pady=(16, 12))

        result_box = ttk.Frame(card, style="Card.TFrame")
        result_box.pack(fill="x")
        self.sender_crc = tk.StringVar(value="CRC32 code: waiting for message")
        ttk.Label(
            result_box, textvariable=self.sender_crc, style="Section.TLabel"
        ).pack(anchor="w")
        self.sender_status = tk.StringVar(
            value="Ready. Enter the receiver details and your message."
        )
        ttk.Label(
            result_box, textvariable=self.sender_status, style="Status.TLabel",
            wraplength=850
        ).pack(anchor="w", pady=(6, 0))
        ttk.Label(
            result_box, text=f"Session ID: {self.session_id}",
            style="Muted.TLabel"
        ).pack(anchor="w", pady=(8, 0))

    def _build_receiver(self) -> None:
        card = self._card(self.receiver_tab)

        ttk.Label(
            card, text="Receive and verify messages", style="Title.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            card,
            text="Start the server, then wait for a message from the sender.",
            style="Muted.TLabel"
        ).pack(anchor="w", pady=(4, 16))

        row = ttk.Frame(card, style="Card.TFrame")
        row.pack(fill="x")
        ttk.Label(row, text="Listening TCP port", style="Body.TLabel").pack(side="left")
        self.listen_port = tk.StringVar(value=str(DEFAULT_PORT))
        ttk.Entry(row, textvariable=self.listen_port, width=10).pack(
            side="left", padx=(10, 14)
        )
        self.listen_button = ttk.Button(
            row, text="START LISTENING", style="Primary.TButton",
            command=self.start_server
        )
        self.listen_button.pack(side="left")

        self.receiver_status = tk.StringVar(value="Server stopped.")
        ttk.Label(
            card, textvariable=self.receiver_status, style="Status.TLabel",
            wraplength=850
        ).pack(anchor="w", pady=(12, 14))

        ttk.Label(
            card, text="Shared authentication secret", style="Section.TLabel"
        ).pack(anchor="w", pady=(2, 6))
        self.receiver_secret = tk.StringVar()
        ttk.Entry(card, textvariable=self.receiver_secret, show="*").pack(fill="x")
        ttk.Label(
            card,
            text="Use exactly the same secret entered on the sender computer.",
            style="Muted.TLabel"
        ).pack(anchor="w", pady=(4, 14))

        ttk.Label(
            card, text="RECEIVED MESSAGE  /  VERIFICATION RESULTS",
            style="Section.TLabel"
        ).pack(anchor="w", pady=(2, 7))

        log_frame = tk.Frame(card, bg=WHITE)
        log_frame.pack(fill="both", expand=True)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical")
        scrollbar.pack(side="right", fill="y")
        self.receive_log = tk.Text(
            log_frame, height=18, wrap="word", font=("Consolas", 9),
            state="disabled", bg="#F8FAFC", fg=TEXT,
            relief="solid", bd=1, highlightthickness=1,
            highlightbackground=BORDER, padx=10, pady=9,
            yscrollcommand=scrollbar.set
        )
        self.receive_log.pack(side="left", fill="both", expand=True)
        scrollbar.configure(command=self.receive_log.yview)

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
            self.sender_crc.set(f"CRC32 error-detection code: {packet['crc32']}")
            with socket.create_connection((host, port), timeout=10) as sock:
                send_packet(sock, packet)

            sent_sequence = self.next_sequence
            self.next_sequence += 1
            self.sequence_display.set(str(self.next_sequence))
            self.sender_status.set(
                f"Message sent successfully. Sequence number: {sent_sequence}  |  "
                f"Timestamp (UTC): {packet['timestamp_utc']}"
            )
            messagebox.showinfo(
                "Message sent",
                f"Message {sent_sequence} was sent with CRC32 and HMAC-SHA256."
            )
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
            self.receiver_status.set(
                f"SERVER ONLINE — listening on all IPv4 interfaces, TCP port {port}."
            )
            self.server_thread = threading.Thread(
                target=self._server_loop, daemon=True
            )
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
                self.root.after(
                    0, self._append_log,
                    f"REJECTED PACKET: {exc}\n{'-' * 65}\n"
                )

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
                f"MESSAGE ACCEPTED — sequence {result['sequence_number']} from "
                f"{sender} ({sender_ip})."
            )
            self._append_log(record)
        except ProtocolError as exc:
            self.receiver_status.set(f"MESSAGE REJECTED — {exc}")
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
