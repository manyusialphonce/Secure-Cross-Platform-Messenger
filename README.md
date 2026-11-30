# ASSIGNMENT QUESTION

> **CREATE A PYTHON APPLICATION. IT MUST HAVE A GUI THAT WILL SEND INFORMATION FROM A SENDER TO A RECEIVER, AND THE INFORMATION SHOULD BE ENCRYPTED AND DECRYPTED ACROSS TWO DIFFERENT OPERATING SYSTEMS. USE WIRESHARK TO INSPECT THE NETWORK TRAFFIC.**
>
> **DEADLINE / PRESENTATION:** Before the next session — prepare and deliver a presentation to the class (Kajirunga).

---

# Secure Cross-Platform Messenger

A Python desktop GUI application for securely sending a message from one computer to another across different operating systems. It encrypts the message before transmission, authenticates it at the receiver, and uses Wireshark to inspect the network traffic.

> **Assignment alignment:** The working messenger uses AES-256-GCM authenticated encryption. If your lecturer's earlier requirement to demonstrate a *substitution or transposition cipher* is still part of the marking rubric, see the separate Classical Cipher Lab section and `classical_ciphers.py`. A classical cipher is educational only and must not replace AES for the actual secure network message.

## 1. Assignment requirements covered

| Requirement | Project implementation / evidence |
|---|---|
| Python application | `main.py` |
| GUI | Tkinter Sender and Receiver tabs |
| Sender transmits information | TCP client sends a length-prefixed JSON payload |
| Receiver receives information | TCP server listens on port 50000 |
| Encryption before sending | AES-256-GCM |
| Decryption at receiver | Receiver derives the same key and authenticates/decrypts |
| Two different operating systems / two machines | Run sender and receiver on separate Windows and Linux/Kali computers |
| Network traffic inspection | Wireshark filter `tcp.port == 50000`, then Follow TCP Stream |
| Tests | `test_encryption.py` and `python -m unittest -v` |
| Classical substitution cipher, if still required | `classical_ciphers.py` and its tests |

## 2. Architecture and message flow

```text
Computer A (Sender: Windows)
  User enters plaintext + shared passphrase
        |
        v
  PBKDF2-HMAC-SHA256 derives 256-bit key
        |
        v
  AES-256-GCM encrypts and authenticates plaintext
        |
        v
  JSON {algorithm, salt, nonce, ciphertext}
        |
        | TCP over LAN, destination port 50000
        v
Computer B (Receiver: Linux/Kali)
  TCP server receives complete JSON payload
        |
        v
  User enters the same shared passphrase
        |
        v
  PBKDF2 derives the same key
        |
        v
  AES-GCM verifies authentication tag and decrypts
        |
        v
  Original plaintext is displayed only if authentication succeeds

Wireshark observes the TCP traffic on either computer.
```

## 3. Technology and security design

- **Language:** Python 3.
- **GUI:** Tkinter.
- **Networking:** TCP sockets with a 4-byte network-order message-length prefix.
- **Encryption:** AES-256-GCM (authenticated encryption).
- **Key derivation:** PBKDF2-HMAC-SHA256, 600,000 iterations, 16-byte random salt.
- **Nonce:** 12 cryptographically random bytes for each message.
- **Integrity/authenticity of ciphertext:** AES-GCM authentication tag. Wrong password or modified ciphertext causes authentication/decryption failure.
- **Encoding:** JSON and Base64 for safe transport of binary salt, nonce and ciphertext.
- **Port:** TCP 50000 by default.
- **Password handling:** The shared password is entered independently on sender and receiver; it is never included in the network payload.
- **Randomness:** Salt and nonce are generated using Python's operating-system-backed `os.urandom()`.

The salt and nonce are not secret. The password and derived key are secret. AES-GCM ciphertext includes the authentication tag.

## 4. Requirements before starting

### Hardware / network
- Two computers (recommended: one Windows and one Linux/Kali Linux).
- Both computers connected to the same private LAN/Wi-Fi or another authorized reachable network.
- Permission to configure the receiver computer's firewall.
- A microphone/projector is optional for presentation.

### Software
- Python 3.9 or later on both computers.
- PyCharm (as required by the coursework / for development).
- Wireshark installed on at least one computer.
- Git (optional, for cloning the repository).
- Python dependency: `cryptography`.

### Repository
GitHub: https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger

Clone:
```bash
git clone https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger.git
cd Secure-Cross-Platform-Messenger
```

## 5. Environment setup

### Windows (PowerShell)
```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m tkinter
```
If PowerShell blocks activation, either use the PyCharm terminal configured for PowerShell or run the environment's Python directly:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Linux / Kali Linux (Bash)
```bash
python3 --version
sudo apt update
sudo apt install -y python3 python3-venv python3-tk python3-pip
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m tkinter
```

### PyCharm
1. Open the cloned project folder.
2. Open **Settings > Project > Python Interpreter**.
3. Select the existing interpreter at `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python` (Linux).
4. Confirm `cryptography` is installed in that interpreter.
5. Open `main.py` and run it.
6. Repeat the setup on the second computer. Do not copy the virtual environment folder between operating systems; create a separate environment on each machine.

## 6. Run the application

On both computers:
```bash
python main.py
```

The window has two tabs:
- **Sender:** receiver IP, port, message and shared password; click **Encrypt and Send**.
- **Receiver:** listening port; click **Start Listening**. After a packet arrives, enter the same password and click **Authenticate and Decrypt**.

### First, perform a local smoke test
Before using two machines, run two application instances on one computer:
1. In instance A, open Receiver and start listening on port 50000.
2. In instance B, open Sender and set receiver IP to `127.0.0.1`, port to `50000`.
3. Send a test message and decrypt it in the receiver.
4. This only checks the application locally. It does **not** replace the required two-computer / two-OS demonstration.

## 7. Two-computer, two-operating-system demonstration

### Step A — Prepare the receiver computer (Computer B)
1. Connect Computer B to the private lab network.
2. Run `ipconfig` on Windows or `ip addr` on Linux to find its active LAN IPv4 address.
3. Start the application and open the Receiver tab.
4. Confirm port `50000` and click **Start Listening**.
5. Record the receiver IPv4 address for the sender.
6. Allow inbound TCP port 50000 on the receiver firewall, restricted to the trusted/private network.

Windows PowerShell (run as Administrator; use only on a trusted private network):
```powershell
New-NetFirewallRule -DisplayName "Secure Messenger TCP 50000" -Direction Inbound -Protocol TCP -LocalPort 50000 -Action Allow -Profile Private
```
Ubuntu/Kali with UFW, if UFW is enabled:
```bash
sudo ufw allow 50000/tcp
sudo ufw status
```
Do not expose this educational server to the public internet. Remove the temporary firewall rule after the lab if it is no longer needed.

### Step B — Prepare the sender computer (Computer A)
1. Connect Computer A to the same reachable private network.
2. Start the application and open Sender.
3. Enter Computer B's actual LAN IPv4 address (not `127.0.0.1`).
4. Enter port `50000`.
5. Enter a test message, for example: `CYBERSECURITY_DEMO_PLAINTEXT_123`.
6. Agree on a strong shared demo passphrase through a separate trusted channel. Use at least 8 characters; a longer unique passphrase is recommended.
7. Click **Encrypt and Send**.

### Step C — Receive and decrypt
1. Confirm the receiver reports that an encrypted message arrived.
2. Inspect the ciphertext shown in the Receiver tab.
3. Enter the exact same passphrase.
4. Click **Authenticate and Decrypt**.
5. Confirm the original message appears.
6. As a negative test, try a wrong passphrase; the application must not display plaintext.
7. Do not put the real shared passphrase in screenshots, the report, GitHub, or presentation slides.

## 8. Wireshark packet capture and analysis

### Capture procedure
1. Open Wireshark on Computer A or B.
2. Select the active network interface (Wi-Fi or Ethernet).
3. Start capture before sending the test message.
4. Enter this display filter:
   ```text
   tcp.port == 50000
   ```
5. Send the unique plaintext test phrase from Computer A.
6. Stop capture after Computer B receives the message.
7. Select a packet belonging to the connection.
8. Choose **Follow > TCP Stream**.
9. Inspect the reconstructed application stream.

### What to explain
- The payload contains JSON metadata such as algorithm name, KDF name, iteration count, salt and nonce.
- The message content is Base64-encoded ciphertext, not readable plaintext.
- Search visually for the unique test phrase; it should not appear in the encrypted application payload.
- TCP/IP metadata remains observable: source/destination IP addresses, ports, packet sizes, timing and connection information.
- Encryption protects message content; it does not conceal all network metadata.
- TCP can split the application data across multiple packets. Follow TCP Stream reconstructs the byte stream.
- Base64 is only an encoding format, not encryption. AES-GCM provides the confidentiality and authentication.

### Evidence to capture
- Screenshot 1: application Sender tab before sending (hide the password).
- Screenshot 2: Receiver tab showing ciphertext received.
- Screenshot 3: Receiver tab showing successfully decrypted test message.
- Screenshot 4: Wireshark packet list with `tcp.port == 50000`.
- Screenshot 5: Follow TCP Stream showing metadata/ciphertext and no visible test plaintext.
- Screenshot 6: successful test command output.
- Keep screenshots authentic; do not edit packet content or invent results.

## 9. Automated testing

From the project root with the virtual environment activated:
```bash
python -m unittest -v
```

Current automated test coverage in `test_encryption.py`:
1. Correct password decrypts to the original message (round-trip).
2. Incorrect password is rejected.
3. Modified ciphertext is rejected by authentication.
4. Empty plaintext is rejected.

Record the actual command output and date in your report. Do not write that tests passed until you have run them on your machine.

### Manual integration test matrix

| Test | Procedure | Expected result |
|---|---|---|
| Local connection | Sender to 127.0.0.1 receiver | Message arrives and decrypts |
| Cross-OS connection | Windows sender to Linux receiver (or reverse) | Message arrives and decrypts |
| Wrong password | Enter a different receiver password | Authentication/decryption fails |
| Tampered ciphertext | Modify one ciphertext character in a controlled test | Authentication/decryption fails |
| Receiver not running | Send while receiver is stopped | Connection error is shown |
| Wrong IP/port | Use an invalid destination | Connection failure/timeout is shown |
| Wireshark inspection | Capture while sending | Encrypted payload is visible, plaintext phrase is not |

## 10. Classical cipher requirement (only if lecturer still requires it)

The separate `classical_ciphers.py` file demonstrates a Caesar substitution cipher for learning and comparison. It is **not secure** and is not used to protect the network message. If the marking rubric specifically requires the messenger itself to use substitution/transposition, confirm that with the lecturer before submission: AES-GCM alone does not satisfy a classical-cipher-only requirement. Explain the difference between a historical classroom cipher and modern authenticated encryption.

## 11. Troubleshooting

| Problem | Likely cause | Action |
|---|---|---|
| `ModuleNotFoundError: cryptography` | Dependency installed in another Python environment | Activate this project's `.venv`; run `python -m pip install -r requirements.txt` |
| Tkinter import/display error | Tk package missing on Linux | Install `python3-tk`, then rerun |
| Connection refused | Receiver not listening / wrong port | Start Receiver first; verify IP and port |
| Connection timeout | Firewall or network isolation | Check private LAN, firewall rule, Wi-Fi client isolation and IP |
| Wrong destination | Used sender's IP or localhost across two machines | Use receiver's LAN IPv4 address |
| Address already in use | Another service occupies port | Stop the other process or choose the same alternate port on both ends |
| Decryption/authentication fails | Wrong passphrase or altered packet | Re-enter the exact passphrase; send a fresh message |
| No Wireshark packets | Wrong interface or filter | Capture on active interface; use `tcp.port == 50000` |
| Plaintext phrase visible in capture | Captured wrong traffic or inspected unrelated data | Verify TCP stream and unique test phrase; repeat controlled capture |

## 12. Limitations and security hardening

This is an educational prototype, not a production messenger:
- Password-based shared-key setup is manual; there is no authenticated public-key exchange.
- There is no certificate-based peer identity verification, forward secrecy or replay protection.
- TCP/IP metadata is visible.
- The app has no persistent message history, user accounts, multi-user identity system or end-to-end key management.
- A weak passphrase can be attacked offline if a captured payload is available; use a long random passphrase.
- The receiver listens on all IPv4 interfaces; restrict access with a private network and host firewall.
- The default port is configurable, but both sender and receiver must use the same port.
- For production, use a reviewed protocol such as TLS 1.3 with certificate validation and a secure identity/key-management design rather than inventing a custom protocol.

## 13. Suggested project report structure

Use the separate `PROJECT_REPORT_TEMPLATE.md` as the report checklist. It covers:
1. Title page and abstract.
2. Introduction and problem statement.
3. Objectives and requirements.
4. Background: encryption, decryption, AES-GCM, PBKDF2, TCP/IP and Wireshark.
5. System architecture and methodology.
6. Implementation and GUI explanation.
7. Network setup and two-OS demonstration.
8. Wireshark capture and analysis.
9. Test plan, actual results and evidence.
10. Security analysis and limitations.
11. Conclusion, recommendations and references.

## 14. Presentation order

Use `PRESENTATION_AND_VIVA_GUIDE.md` for a timed presentation flow, demo script, expected questions and answers. A clear live demonstration should show:
1. Both OSes and both running application instances.
2. Receiver listening.
3. Sender encrypting and sending a unique test phrase.
4. Receiver decrypting with the shared passphrase.
5. Wireshark showing the TCP stream and ciphertext.
6. Wrong-password test failing safely.
7. Test results and project limitations.

## 15. Final submission checklist

- [ ] Project opens in PyCharm on both computers.
- [ ] Dependencies installed separately on both OSes.
- [ ] Local smoke test completed.
- [ ] Actual two-computer / two-OS test completed.
- [ ] Receiver IP and TCP port verified.
- [ ] Firewall configured only for the private lab network.
- [ ] Correct-password decryption demonstrated.
- [ ] Wrong-password rejection demonstrated.
- [ ] Wireshark capture saved and screenshots collected.
- [ ] Automated tests executed and actual output recorded.
- [ ] Report completed with real evidence, not assumed results.
- [ ] Presentation and viva questions rehearsed.
- [ ] No passwords, private keys or sensitive data committed to GitHub.
- [ ] Classical cipher requirement checked against the lecturer's final rubric.

## 16. Repository files

- `main.py` — GUI, TCP sender/receiver, AES-GCM encryption/decryption.
- `requirements.txt` — Python dependency list.
- `test_encryption.py` — automated AES encryption tests.
- `classical_ciphers.py` — educational Caesar substitution cipher.
- `test_classical_ciphers.py` — classical cipher tests.
- `PROJECT_REPORT_TEMPLATE.md` — report writing structure.
- `PRESENTATION_AND_VIVA_GUIDE.md` — presentation and oral defence guide.
- `SUBMISSION_CHECKLIST.md` — final verification checklist.
