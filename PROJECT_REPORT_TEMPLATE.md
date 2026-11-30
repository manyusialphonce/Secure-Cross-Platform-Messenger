# Project Report Template
## Network Authentication and Error Detection System

> Complete this report using your own environment details and actual test evidence. Do not invent test results.

## Title page
- Institution:
- Course / unit:
- Assignment title: Network Authentication and Error Detection System
- Student name / registration number:
- Lecturer:
- Submission date:

## Abstract
Summarize the problem, Python GUI solution, TCP communication across two networks, HMAC-SHA256 authentication, CRC32 error detection, sequence numbers, timestamps, testing and Wireshark analysis.

## 1. Introduction
Explain data communication and why authentication, error detection, sequencing and timestamps matter.

## 2. Problem statement
Describe the need to exchange messages across two different networks while verifying sender authenticity, detecting corruption, identifying message order and recording transmission time.

## 3. Objectives
- Build a Python GUI with Sender and Receiver.
- Authenticate packets using HMAC-SHA256.
- Detect accidental data corruption using CRC32.
- Generate and validate sequence numbers.
- Generate and validate UTC timestamps.
- Exchange packets over TCP/IP across two routed networks.
- Inspect packets using Wireshark.

## 4. Requirements
Document hardware, operating systems, Python version, PyCharm, network topology, router/VPN, firewall and Wireshark.

## 5. Background / theory
Explain:
- Authentication and shared-secret HMAC-SHA256.
- PBKDF2 and random salt.
- CRC32 and its limitations.
- Sequence numbers, duplicate and out-of-order detection.
- ISO-8601 UTC timestamps and clock skew.
- TCP sockets, IP addressing, routing and ports.
- Wireshark and Follow TCP Stream.

## 6. System design
Insert an architecture diagram. Explain sender processing, packet fields, TCP framing and receiver validation order.

## 7. Implementation
Explain `main.py`, `protocol.py`, GUI components, packet structure and important functions:
- `create_packet()`
- `calculate_crc32()`
- `validate_packet()`
- `send_packet()`
- `receive_packet()`

## 8. Network topology and methodology
- Sender OS / device:
- Sender IP and subnet:
- Receiver OS / device:
- Receiver IP and subnet:
- Router / VPN path:
- TCP port:
- Firewall scope:
- How you verified that the networks are different and routed:

## 9. Testing and actual results
Include the actual output from `python -m unittest -v` and a manual test table.

| Test | Expected result | Actual result | Evidence |
|---|---|---|---|
| Correct shared secret | HMAC accepted | | |
| Incorrect secret | Authentication rejected | | |
| Message modified | CRC mismatch / rejection | | |
| Metadata modified | HMAC rejected | | |
| Correct sequence | Accepted | | |
| Duplicate / old sequence | Rejected | | |
| Forward sequence gap | Accepted with missing count displayed | | |
| Fresh timestamp | Accepted | | |
| Stale timestamp | Rejected | | |
| Two routed networks | Message received | | |

## 10. Wireshark analysis
Insert screenshots. Identify source/destination IP, TCP ports, sequence number at application level, timestamp, CRC32, HMAC and message field. Explain that message content is visible because this corrected assignment does not require encryption.

## 11. Security analysis and limitations
Discuss the distinction between CRC32 and HMAC, shared-secret management, replay limitations after receiver restart, clock synchronization, visible plaintext and why the prototype is not production-ready.

## 12. Conclusion and recommendations
Summarize what was actually implemented and tested. Recommend TLS 1.3 and managed identity/key exchange for production.

## References
- Python documentation: https://docs.python.org/3/
- Python socket documentation: https://docs.python.org/3/library/socket.html
- Python hmac documentation: https://docs.python.org/3/library/hmac.html
- Python hashlib documentation: https://docs.python.org/3/library/hashlib.html
- Wireshark User Guide: https://www.wireshark.org/docs/wsug_html_chunked/
