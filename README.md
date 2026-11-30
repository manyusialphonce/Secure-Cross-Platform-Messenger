# CORRECTED CYBERSECURITY ASSIGNMENT

> **ASSIGNMENT:** Create an application/program that contains **Authentication and Error Detection** and operates across **two different networks**. The application should be able to detect and display:
> 1. Sequence Numbers
> 2. Error Detection Codes
> 3. Timestamps
>
> **Important correction:** This is the corrected assignment announced by the lecturer. Ignore the earlier assignment as the submission requirement. The earlier encryption/decryption task is not the current required task.

---

# Network Authentication and Error Detection System

A Python desktop GUI application with a TCP sender and receiver. It demonstrates message authentication, CRC32 error detection, sequence numbering, timestamp validation and communication across two routed networks.

## 1. Assignment requirements mapped to the implementation

| Lecturer requirement | Implementation | Where it is displayed |
|---|---|---|
| Python application | Python 3 | `main.py`, `protocol.py` |
| GUI | Tkinter | Sender and Receiver tabs |
| Authentication | HMAC-SHA256 using a shared secret and PBKDF2-derived key | Receiver verification status |
| Error detection | CRC32 over UTF-8 message bytes | Sender and Receiver |
| Sequence numbers | Monotonically increasing number per sender session | Sender and Receiver |
| Timestamps | ISO-8601 UTC timestamp; receiver rejects timestamps older/newer than allowed 5-minute window | Sender and Receiver |
| Two different networks | TCP/IP across two routed subnets or an authorized VPN | Live network demonstration |
| Wireshark | Capture and inspect the application protocol | Wireshark packet list / TCP stream |

## 2. Architecture

```text
Network A — Computer A (Sender)
  Sender ID + message + shared secret
              |
              v
  CRC32(message) + sequence number + UTC timestamp
              |
              v
  HMAC-SHA256 authenticates all packet fields
              |
              v
  JSON packet + TCP length prefix
              |
       Router / routed path / authorized VPN
              |
              v
Network B — Computer B (Receiver)
  Receive TCP packet and parse JSON
              |
              v
  Check expected sequence number
              |
              v
  Recalculate CRC32 and compare error-detection code
              |
              v
  Validate timestamp freshness
              |
              v
  Verify HMAC-SHA256 using shared secret
              |
              v
  Display accepted message and all required fields
```

## 3. Important concepts

### Authentication — HMAC-SHA256
Sender and receiver independently enter the same shared secret. The secret is never sent over the network. The application derives an authentication key using PBKDF2-HMAC-SHA256 with a random salt and signs the packet fields using HMAC-SHA256. The receiver recomputes the HMAC and compares it using a constant-time comparison.

This demonstrates possession of the shared secret. It is not a full user-account system or certificate-based identity infrastructure. It is **message authentication**, not username/password login authentication. If the lecturer's marking rubric specifically requires users to log in with accounts, confirm that distinction with the lecturer before submission.

### Error Detection Code — CRC32
The sender calculates CRC32 from the UTF-8 message bytes and includes the 8-character hexadecimal code in the packet. The receiver calculates CRC32 again and compares the values. A mismatch causes rejection.

CRC32 is designed to detect accidental corruption. It is not cryptographic authentication; HMAC provides protection against intentional packet modification.

### Sequence Numbers
Each sender application session starts at sequence 1 and increases after each successful send. The receiver tracks the last accepted number for each sender/session and expects the next number. Duplicate or out-of-order messages are rejected. A forward sequence gap is accepted but explicitly displayed as the number of missing messages, so one rejected/lost packet does not block all later communication. These are **application-level message sequence numbers** created by this program. Wireshark also shows TCP segment sequence numbers at the transport layer; they are different counters serving different purposes. For the assignment's displayed message sequence number, use the value shown in the GUI / JSON `sequence_number` field.

### Timestamps
The sender attaches an ISO-8601 UTC timestamp. The receiver parses it and accepts only timestamps within a five-minute clock-skew window. Keep both computers' clocks synchronized for the demonstration.

### TCP/IP
TCP provides a reliable ordered byte stream. The application adds a four-byte network-order length prefix so the receiver knows the size of each JSON packet.

## 4. Technologies and requirements

- Python 3.10 or later recommended.
- Tkinter GUI (included with many Python distributions; Linux may require `python3-tk`).
- TCP sockets, JSON, HMAC, hashlib, zlib, datetime and threading from the Python standard library.
- PyCharm for project development.
- Wireshark for packet capture.

No third-party Python packages are required.

## 5. Project files

- `main.py` — Sender/Receiver Tkinter GUI and TCP networking.
- `protocol.py` — packet construction, CRC32, HMAC authentication, sequence and timestamp validation.
- `test_protocol.py` — automated unit tests.
- `requirements.txt` — notes that no third-party packages are required.
- `PROJECT_REPORT_TEMPLATE.md` — report structure.
- `PRESENTATION_AND_VIVA_GUIDE.md` — presentation plan and oral questions.
- `SUBMISSION_CHECKLIST.md` — verification checklist.

## 6. Complete installation and running guide

For detailed, step-by-step instructions covering Windows PowerShell, Ubuntu, Debian, Kali Linux, Fedora, Arch/Manjaro, PyCharm, virtual environments, firewall configuration, two-network connectivity, Sender/Receiver operation, Wireshark and troubleshooting, see **[RUNNING_GUIDE.md](RUNNING_GUIDE.md)**.

## 7. Quick setup reference

## 7. Setup in PyCharm

### Windows PowerShell
```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m tkinter
python -m unittest -v
python main.py
```

If activation is blocked, run the environment interpreter directly:
```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

### Ubuntu / Kali Linux
```bash
python3 --version
sudo apt update
sudo apt install -y python3 python3-venv python3-tk
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

Open the repository folder in PyCharm and select the virtual environment interpreter. Repeat setup independently on each computer. Do not copy a Windows virtual environment to Linux or vice versa.

## 7. Running the application

### Receiver computer
1. Start `python main.py`.
2. Open the **Receiver** tab.
3. Enter TCP port `50000`.
4. Enter the shared authentication secret (at least 12 characters).
5. Click **Start Listening**.
6. Find and record the receiver's reachable IP address.

### Sender computer
1. Start `python main.py`.
2. Open the **Sender** tab.
3. Enter the receiver's reachable IP address and port `50000`.
4. Enter a Sender ID, for example `Student-Sender`.
5. Enter the exact same shared secret as the receiver.
6. Type a message and click **Calculate CRC32 and Authenticate + Send**.
7. The GUI displays the CRC32 code, sequence number and send timestamp.

### Receiver verification
The receiver displays:
- Accepted or rejected status.
- HMAC authentication result.
- CRC32 error-detection result.
- Sender ID and source IP.
- Session ID.
- Sequence number.
- UTC timestamp.
- CRC32 code.
- Received message.

The receiver secret must be entered before packets arrive. The secret is not included in the packet.

## 8. Demonstrating two different networks

**Two computers on the same Wi-Fi/LAN are not proof of two different networks.** Record the network/subnet of each computer and demonstrate that traffic crosses a routed boundary.

Recommended controlled lab:
- Network A: Sender computer, e.g. subnet `192.168.10.0/24`.
- Network B: Receiver computer, e.g. subnet `192.168.20.0/24`.
- A router or Layer-3 device routes between the two subnets.
- Ensure the receiver's IP is reachable from Network A.
- Allow inbound TCP port 50000 only from the trusted lab subnet/source.

If the two networks are physically separate and there is no direct route, use an institution-approved VPN (for example, a lab VPN) rather than exposing this educational server to the public internet. Do not configure public port forwarding for this coursework prototype.

### Verify connectivity
On Windows:
```powershell
ipconfig
Test-NetConnection <RECEIVER_IP> -Port 50000
```

On Linux:
```bash
ip addr
ip route
nc -vz <RECEIVER_IP> 50000
```

The connectivity check should be run only after the receiver starts listening and the authorized lab route/firewall is configured.

### Firewall
Allow inbound TCP/50000 on the receiver only from the trusted lab network. On Windows, use Windows Defender Firewall advanced settings to create a scoped inbound rule. On Linux with UFW, if enabled, use a source-restricted rule, replacing the example subnet with the actual sender network:
```bash
sudo ufw allow from 192.168.10.0/24 to any port 50000 proto tcp
sudo ufw status
```
Remove the temporary lab rule when it is no longer required.

## 9. Wireshark practical

1. Start Wireshark on the sender, receiver or a suitable observation point.
2. Select the active Ethernet/Wi-Fi interface.
3. Start packet capture.
4. Apply display filter:
   ```text
   tcp.port == 50000
   ```
5. Send a message from Network A to Network B.
6. Stop capture and select the TCP conversation.
7. Choose **Follow → TCP Stream**.
8. Locate the JSON fields: `sender_id`, `sequence_number`, `timestamp_utc`, `crc32`, `hmac_sha256`, and `message`.

**Important security observation:** This corrected assignment does not require encryption. The message body is visible in the TCP stream. HMAC authenticates the packet and CRC32 detects accidental corruption; neither hides message content. Do not describe HMAC or CRC32 as encryption.

Evidence to save:
- Sender GUI showing CRC32 and sequence number (do not show the shared secret).
- Receiver GUI showing accepted packet and all fields.
- Wireshark packet list with filter `tcp.port == 50000`.
- Follow TCP Stream showing the JSON packet.
- Terminal output of automated tests.
- Screenshot or diagram showing the two different subnets and route.

## 10. Automated tests

Run:
```bash
python -m unittest -v
```

Tests cover:
1. Valid packet authentication.
2. Deterministic CRC32 calculation.
3. Wrong shared secret rejection.
4. Message modification / CRC mismatch.
5. Metadata modification / HMAC failure.
6. Duplicate/out-of-order sequence rejection and sequence-gap reporting.
7. Stale timestamp rejection.
8. Empty message rejection.
9. Too-short shared secret rejection.
10. Unicode message support.

Record the real test output. Do not claim tests passed until the command has been executed in your environment.

## 11. Security limitations

- Message contents are not encrypted and are visible in Wireshark.
- Shared-secret authentication proves knowledge of the secret, not a verified real-world identity.
- The receiver keeps sequence state in memory; restarting it resets the sequence history.
- Sequence tracking is scoped to sender ID and session ID.
- Timestamp freshness depends on reasonably synchronized system clocks.
- CRC32 is not collision-resistant and must not be used for security authentication.
- HMAC-SHA256 provides cryptographic message authentication when the shared secret is strong and protected.
- This is an educational lab prototype, not a production protocol.
- Use TLS 1.3 with certificate validation and a reviewed identity/key-management design for production systems.

## 12. Troubleshooting

| Problem | Likely cause | What to check |
|---|---|---|
| Connection refused | Receiver not listening | Start Receiver and confirm port |
| Connection timeout | No route or firewall block | Check IP, route, subnet and scoped firewall rule |
| HMAC authentication failed | Different secret or modified fields | Confirm same secret; inspect packet |
| CRC32 mismatch | Message or CRC changed | Re-send; inspect packet integrity |
| Sequence error | Duplicate, skipped or out-of-order sequence | Restart both app sessions for a clean demo |
| Timestamp outside window | Computer clocks differ or packet delayed | Synchronize system clocks |
| Tkinter missing on Linux | Tk package not installed | Install `python3-tk` |
| No Wireshark packets | Wrong interface or filter | Select active interface; use `tcp.port == 50000` |

## 13. Report and presentation

Use:
- `PROJECT_REPORT_TEMPLATE.md`
- `PRESENTATION_AND_VIVA_GUIDE.md`
- `SUBMISSION_CHECKLIST.md`

The presentation must demonstrate actual communication across two different networks, not merely two application windows on localhost.

---

**Repository:** https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger
