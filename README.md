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

## 6. Complete installation and setup — follow the operating-system order

This section contains the full setup procedure in this README. Follow the operating-system instructions for **both computers**. Computer A will be the Sender and Computer B will be the Receiver.

### 6.1 Download the project

Repository: https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger

**Option A — Download ZIP (no Git required)**

1. Open the repository link in a browser.
2. Click **Code → Download ZIP**.
3. Extract the ZIP archive.
4. Open the extracted `Secure-Cross-Platform-Messenger` folder.
5. Confirm that `main.py`, `protocol.py` and `test_protocol.py` are visible.
6. Repeat these steps on the second computer.

**Option B — Clone with Git**

Open PowerShell on Windows or Terminal on Linux:

```bash
git clone https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger.git
cd Secure-Cross-Platform-Messenger
```

If Git is not installed, use the ZIP method or install Git from its official distribution.

### 6.2 Windows 10/11 — complete setup and run (PowerShell)

**Finish this entire Windows section on both Windows computers before moving to Linux.**

**Step 1 — Open PowerShell in the project directory**

Open the extracted project folder in File Explorer, click the address bar, type `powershell`, then press Enter.

Alternatively, navigate to the actual folder path:

```powershell
cd "$HOME\Downloads\Secure-Cross-Platform-Messenger"
```

**Step 2 — Check Python**

```powershell
py --version
```

If `py` is unavailable, try:

```powershell
python --version
```

Install Python 3.10 or later from https://www.python.org/downloads/ if neither command works. During installation, enable **Add Python to PATH**, then close and reopen PowerShell.

**Step 3 — Create a virtual environment**

```powershell
py -m venv .venv
```

**Step 4 — Activate it**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, do not change the machine-wide execution policy just for this project. Run the virtual environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

When activation succeeds, the prompt normally shows `(.venv)`.

**Step 5 — Check Tkinter GUI support**

```powershell
python -m tkinter
```

A small Tk window should open. Close it. If Tkinter is missing, repair/reinstall Python with Tcl/Tk support.

**Step 6 — Install requirements**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

This project uses the Python standard library; no third-party application packages are required.

**Step 7 — Run automated tests**

```powershell
python -m unittest -v
```

Check the real output. A successful run ends with `OK`. Do not report tests as passed until you have executed the command and seen the result.

**Step 8 — Start the GUI**

```powershell
python main.py
```

The application window should open with **Sender** and **Receiver** tabs. Keep PowerShell open while running the application.



**Step 9 — Run the complete Sender/Receiver workflow on Windows**

First decide the roles:
- **Computer A:** Sender.
- **Computer B:** Receiver (Windows or another supported OS).

On the Receiver computer:
1. Open PowerShell in the project folder and activate its own `.venv`.
2. Run `python main.py`.
3. Open the **Receiver** tab, enter port `50000` and a shared secret of at least 12 characters.
4. Click **Start Listening** and keep the application open.
5. Find the Receiver computer's IPv4 address using `ipconfig`; use the active Wi-Fi/Ethernet adapter.

On the Sender computer:
1. Open PowerShell in the project folder and activate its own `.venv`.
2. Run `python main.py` and open the **Sender** tab.
3. Enter the Receiver's reachable IPv4 address and port `50000`.
4. Enter a Sender ID, the exact same shared secret and a test message.
5. Click **Calculate CRC32 and Authenticate + Send**.
6. Confirm that the Receiver displays the message, HMAC result, CRC32 result, sequence number and timestamp.

**Step 10 — Windows Firewall (Receiver computer)**

If Windows Firewall blocks the connection, create an inbound rule for TCP port `50000` using **Windows Defender Firewall with Advanced Security → Inbound Rules → New Rule → Port → TCP → Specific local ports: 50000 → Allow**. Apply it only to the trusted lab profile and, where possible, restrict **Remote IP address** to the Sender computer or authorized lab subnet. Do not disable the firewall.

**Step 11 — Verify the Windows connection**

Start the Receiver first, then run this on the Sender computer:

```powershell
Test-NetConnection <RECEIVER_IP> -Port 50000
```

A successful connection test reports `TcpTestSucceeded : True`. Replace the placeholder with the actual Receiver IP. This verifies TCP reachability; send a GUI message to verify the application protocol.

### 6.3 Ubuntu Linux — complete setup and run

**Only move to this section after completing the Windows procedure above.**

**Step 1 — Open Terminal in the project directory**

Open the extracted folder in the file manager, right-click an empty area and select **Open in Terminal** (wording may vary). Or navigate to the actual path, for example:

```bash
cd ~/Downloads/Secure-Cross-Platform-Messenger
```

**Step 2 — Update package information**

```bash
sudo apt update
```

**Step 3 — Install Python, venv, pip and Tkinter**

```bash
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

**Step 4 — Verify Python and Tkinter**

```bash
python3 --version
python3 -m tkinter
```

A small Tk test window should appear. Close it.

**Step 5 — Create and activate the virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The terminal prompt normally shows `(.venv)`.

**Step 6 — Install requirements**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

No third-party application packages are expected.

**Step 7 — Run automated tests**

```bash
python -m unittest -v
```

Inspect the actual result; a successful run ends with `OK`.

**Step 8 — Launch the GUI**

```bash
python main.py
```

The Sender/Receiver desktop window should appear. Keep Terminal open while the program is running.



**Step 9 — Run the complete Sender/Receiver workflow on Ubuntu**

On the Receiver computer:
1. Open Terminal in the project directory and activate its own environment with `source .venv/bin/activate`.
2. Launch using `python main.py`.
3. Open the **Receiver** tab, set port `50000`, enter a shared secret of at least 12 characters, and click **Start Listening**.
4. Find the Receiver IP using `ip addr`; use the active Wi-Fi/Ethernet interface IPv4 address.

On the Sender computer:
1. Complete the Ubuntu installation above and create a separate `.venv`.
2. Activate it using `source .venv/bin/activate`, then run `python main.py`.
3. Open **Sender**, enter the Receiver's reachable IP, port `50000`, Sender ID, the same shared secret and a test message.
4. Click **Calculate CRC32 and Authenticate + Send**.
5. Confirm the Receiver displays the accepted message, HMAC status, CRC32 status, sequence number and UTC timestamp.

Verify reachability from the Sender after the Receiver starts listening:

```bash
nc -vz <RECEIVER_IP> 50000
```

If UFW is enabled on the Receiver, allow only the trusted Sender subnet (replace the example with the actual subnet):

```bash
sudo ufw allow from 192.168.10.0/24 to any port 50000 proto tcp
sudo ufw status
```

### 6.4 Other Linux distributions — complete setup and run

The program requires Python 3, virtual-environment support, Tkinter and a graphical desktop session. Package names vary by distribution.

**Debian**

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

**Linux Mint**

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

**Kali Linux**

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

**Fedora**

```bash
sudo dnf install -y python3 python3-pip python3-tkinter
```

**Arch Linux / Manjaro**

```bash
sudo pacman -Syu
sudo pacman -S --needed python tk
```

After installing the packages for your distribution, open Terminal in the repository directory and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

On distributions where only `python3` is available, use `python3` for commands outside the activated environment. If the system has no graphical desktop session, Tkinter cannot show its normal desktop window in that terminal; use a graphical desktop session.



**Complete run procedure for Debian, Linux Mint and Kali Linux**

Run on each computer from the repository folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m unittest -v
python main.py
```

**Complete run procedure for Fedora**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m unittest -v
python main.py
```

**Complete run procedure for Arch Linux and Manjaro**

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m unittest -v
python main.py
```

For each distribution, run `python main.py` on both computers. Start **Receiver** first (Receiver tab → port `50000` → shared secret → **Start Listening**). Then start Sender, enter the Receiver's reachable IP and the same secret, and send a test message. Find the Receiver IP with `ip addr`; test from Sender using `nc -vz <RECEIVER_IP> 50000`. If UFW is enabled, use the source-restricted rule described above. A graphical desktop session is required for Tkinter.

### 6.5 Run with PyCharm (Windows or Linux)

PyCharm is an IDE; Python and Tkinter must still be installed on the operating system.

1. Install and open PyCharm.
2. Select **Open** and choose the repository folder containing `main.py`.
3. Wait for indexing to finish.
4. Open **File → Settings → Project → Python Interpreter** (menu labels may differ slightly by PyCharm version).
5. Choose **Add Interpreter → Add Local Interpreter → Virtualenv**, or select an existing interpreter.
6. Select the project's virtual environment:
   - Windows: `.venv\Scripts\python.exe`
   - Linux: `.venv/bin/python`
7. Apply the selection.
8. Open the PyCharm Terminal and run:

```bash
python -m unittest -v
python main.py
```

You can also right-click `main.py` in the Project panel and select **Run 'main'**. If the GUI does not open, inspect the Run console and verify the selected interpreter.

**Important:** Create a separate virtual environment on each computer. Never copy a Windows `.venv` directory to Linux or copy a Linux `.venv` to Windows.

### 6.6 Quick command reference

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m unittest -v
python main.py
```

If activation is blocked:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

**Ubuntu / Debian / Kali**

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

**Fedora**

```bash
sudo dnf install -y python3 python3-pip python3-tkinter
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

**Arch Linux / Manjaro**

```bash
sudo pacman -Syu
sudo pacman -S --needed python tk
python -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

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

## 10. Latest practical network lab record

The latest hands-on test results, verified observations, incomplete VirtualBox adapter configuration, and remaining steps for the routed two-network demonstration are recorded in:

- [Network Lab Execution Record](docs/NETWORK-LAB-EXECUTION-RECORD.md)

**Current status:** the application message exchange and protocol checks were demonstrated successfully, but the recorded endpoints were on the same `192.168.1.0/24` subnet. Do not claim the two-different-networks requirement is complete until a message is successfully exchanged across two distinct routed subnets.

