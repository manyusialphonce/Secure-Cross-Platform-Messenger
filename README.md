# Secure Cross-Platform Messenger

## Project objective
Build a Python GUI application that sends information from a sender computer to a receiver computer across two operating systems. The message is encrypted before transmission and authenticated/decrypted at the receiver. Wireshark is used to inspect the network traffic and demonstrate that the message content is not sent as readable plaintext.

## Security design
- **GUI:** Tkinter (included with most standard Python installations).
- **Network:** TCP sockets.
- **Encryption:** AES-256-GCM using the `cryptography` package.
- **Key derivation:** PBKDF2-HMAC-SHA256, 600,000 iterations, 16-byte random salt.
- **Nonce:** fresh random 12-byte nonce for every message.
- **Authentication/integrity:** GCM authentication tag is included in the ciphertext output; modified data or an incorrect password causes decryption to fail.
- The password is never transmitted. Sender and receiver must independently enter the same shared password.
- Salt and nonce are sent with the ciphertext; they are not secret.

## Requirements
- Python 3.9+
- PyCharm
- Windows, Linux (including Kali Linux), or macOS
- Both computers connected to the same LAN or another authorized reachable network
- Wireshark for packet capture
- Python package `cryptography`

## Setup in PyCharm
1. Extract the project ZIP.
2. Open the extracted `secure_cross_platform_messenger` folder in PyCharm.
3. Open PyCharm Terminal.
4. Create a virtual environment:
   - Windows: `py -m venv .venv`
   - Linux/macOS: `python3 -m venv .venv`
5. Activate it:
   - Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
   - Windows CMD: `.venv\\Scripts\\activate.bat`
   - Linux/macOS: `source .venv/bin/activate`
6. Install dependency: `python -m pip install -r requirements.txt`
7. Run: `python main.py`

Tkinter is normally included with Python. On some Linux distributions, install the OS package `python3-tk` if Tkinter is missing.

## Two-computer demonstration
### Receiver computer (Computer B)
1. Run the application.
2. Open the Receiver tab.
3. Enter port `50000` and click **Start Listening**.
4. Find the receiver's LAN IPv4 address:
   - Windows: `ipconfig`
   - Linux: `ip addr`
   - macOS: `ifconfig` or System Settings > Network
5. Permit inbound TCP port `50000` in the host firewall on the private/trusted network only.

### Sender computer (Computer A)
1. Run the same application.
2. Open the Sender tab.
3. Enter Computer B's LAN IP address and port `50000`.
4. Type a message.
5. Enter a shared password of at least 8 characters. For the demo, agree on the password verbally or through a separate trusted channel. Do not put it in the message.
6. Click **Encrypt and Send**.

### Receiver
1. The ciphertext should appear in the Receiver tab.
2. Enter the exact same shared password.
3. Click **Authenticate and Decrypt**.
4. The original message should appear only after successful authentication.

You can run both sender and receiver on one computer using `127.0.0.1` for an initial local test, but the final assignment demonstration must use two separate computers and two operating systems.

## Wireshark demonstration
1. Install and open Wireshark on the sender or receiver computer.
2. Select the active Wi-Fi/Ethernet interface.
3. Start packet capture.
4. Use this display filter: `tcp.port == 50000`
5. Send a message containing a unique phrase, for example `CYBERSECURITY_DEMO_PLAINTEXT_123`.
6. Stop capture after the message arrives.
7. Select a TCP packet and use **Follow > TCP Stream**.
8. Explain that the application payload contains JSON metadata (algorithm, salt, nonce) and Base64 ciphertext. The unique plaintext phrase should not appear in the transmitted application data.
9. Explain that TCP headers, IP addresses, ports, packet sizes and timing remain visible. Encryption hides message content; it does not hide all network metadata.

Note: Depending on packet segmentation and capture location, the full application message may span multiple TCP packets. Follow TCP Stream reconstructs the stream.

## Automated tests
Run:
`python -m unittest -v`

The tests check:
- Correct encryption/decryption round trip.
- Rejection of an incorrect password.
- Rejection of modified ciphertext.
- Rejection of an empty message.

## Troubleshooting
- **Connection refused:** receiver must start listening first; check IP and port.
- **Timeout:** check both devices are on a reachable network and firewall permits inbound TCP 50000.
- **Wrong IP:** use the receiver's active LAN IPv4 address. Do not use `127.0.0.1` between two different computers.
- **Address already in use:** close another receiver or choose a different port on both ends.
- **No Tkinter:** install the OS Tkinter package (for Ubuntu/Kali: `sudo apt install python3-tk`).
- **No cryptography module:** activate the project virtual environment and run `python -m pip install -r requirements.txt`.
- **Decryption fails:** verify exact password; also confirm the ciphertext has not been altered.

## Limitations and security considerations
- This is an educational demonstration, not a production messenger.
- AES-GCM is a modern authenticated encryption mode, but password strength and safe password exchange are essential.
- PBKDF2 derives a key from the shared password; a weak password can be guessed offline by an attacker who captures a message. Use a long, unique password.
- The shared password is manually distributed; this project does not implement public-key key exchange, identity verification, forward secrecy, replay protection, or certificate-based peer authentication.
- TCP itself is not encrypted. Only the application message payload is encrypted.
- Do not expose the listening port to the public internet. Use an authorized private lab network.

## Presentation outline
1. Title and problem statement.
2. Objectives and system requirements.
3. Architecture: sender, TCP network, receiver, Wireshark.
4. Encryption process: password -> PBKDF2 -> AES-256-GCM -> ciphertext.
5. Decryption process: received salt/nonce/ciphertext + same password -> key derivation -> authentication -> plaintext.
6. Live demonstration between two operating systems.
7. Wireshark packet capture and Follow TCP Stream.
8. Test results, limitations and conclusion.

## Likely oral questions
- What is encryption? What is decryption?
- What is AES-256-GCM, and why is it suitable?
- What is the purpose of PBKDF2 and salt?
- What is a nonce, and why must it be unique for each key?
- What is the difference between confidentiality and integrity?
- Why does the receiver need the same password?
- What does TCP do? What is an IP address and port?
- What can Wireshark still see after application-level encryption?
- Why is this project not yet a production-grade secure messenger?
