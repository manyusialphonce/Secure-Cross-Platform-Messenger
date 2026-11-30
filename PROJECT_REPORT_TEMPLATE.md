# Project Report Template — Secure Cross-Platform Messenger

> Complete this report using your own environment details, screenshots and actual test output. Do not claim a test or demonstration succeeded until you have performed it.

## Title page
- Institution:
- Department / programme:
- Course / module:
- Assignment title: Secure Cross-Platform Messenger
- Student name / registration number:
- Lecturer:
- Submission date:

## Abstract
Briefly describe the problem, Python GUI solution, two operating systems used, encryption method, TCP communication, Wireshark inspection and actual outcome.

## 1. Introduction
Explain the need to protect messages while they travel across a network. Define sender, receiver, plaintext, ciphertext, encryption and decryption.

## 2. Problem statement
Describe the risk of transmitting readable messages over a network and the need to demonstrate encrypted communication between separate computers / operating systems.

## 3. Objectives
### General objective
Develop a Python GUI application that encrypts a message before sending it from one computer to another and decrypts it at the receiver.

### Specific objectives
- Build sender and receiver GUI interfaces.
- Implement encryption and decryption.
- Transfer encrypted data using TCP sockets.
- Demonstrate communication between two operating systems.
- Capture and inspect traffic using Wireshark.
- Test successful decryption and failure cases.

## 4. Requirements
List hardware, operating systems, Python version, PyCharm, Wireshark, network requirements and Python dependencies actually used.

## 5. Background / theory
Explain:
- Symmetric encryption and shared secret.
- AES-256-GCM and authenticated encryption.
- PBKDF2-HMAC-SHA256, salt and iteration count.
- Nonce and authentication tag.
- TCP, IP address, port and client/server model.
- Wireshark, display filters and Follow TCP Stream.
- If required by the rubric, Caesar substitution cipher and why it is not secure.

## 6. System design
Insert the architecture diagram from README. Describe sender, key derivation, encryption, JSON/Base64 payload, TCP transport, receiver, authentication and decryption.

## 7. Implementation
Explain the purpose of:
- `main.py`
- `derive_key()`
- `encrypt_message()`
- `decrypt_message()`
- `send_packet()` / `receive_packet()`
- Sender and Receiver GUI handlers
- `test_encryption.py`
- Classical cipher module, only if relevant to the rubric.

## 8. Environment setup and methodology
Record exact OS versions, Python versions, installation commands, virtual environment setup, PyCharm interpreter and network topology. Explain the two-computer test procedure.

## 9. Wireshark analysis
Include the capture interface, display filter `tcp.port == 50000`, Follow TCP Stream screenshot and interpretation. State which metadata remains visible and why the plaintext is not visible in the encrypted payload.

## 10. Testing and results
Provide a table with test, procedure, expected result, actual result and PASS/FAIL. Include real command output and screenshots. At minimum cover round-trip, wrong password, tampered ciphertext, empty message, local connection, cross-OS connection and Wireshark capture.

## 11. Security analysis
Discuss confidentiality, integrity, password handling, visible network metadata, offline guessing risk, replay protection absence, peer authentication absence and why this is an educational prototype.

## 12. Limitations and future improvements
Discuss TLS 1.3, certificate/peer authentication, secure key exchange, forward secrecy, replay protection, safer session management, logging and packaging as possible future improvements.

## 13. Conclusion
Summarize only what was actually implemented and verified against the objectives.

## References
Use authoritative sources and cite the documentation actually consulted:
- Python documentation: https://docs.python.org/3/
- Python socket documentation: https://docs.python.org/3/library/socket.html
- Python tkinter documentation: https://docs.python.org/3/library/tkinter.html
- cryptography AES-GCM documentation: https://cryptography.io/en/latest/hazmat/primitives/aead/
- cryptography PBKDF2 documentation: https://cryptography.io/en/latest/hazmat/primitives/key-derivation-functions/
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- NIST SP 800-38D (GCM): https://csrc.nist.gov/pubs/sp/800/38/d/final
