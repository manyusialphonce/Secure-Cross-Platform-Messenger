# Presentation and Viva Guide
## Network Authentication and Error Detection System

Suggested duration: 8–10 minutes. Use actual screenshots and a live demonstration. Do not claim a test passed unless you performed it.

## 1. Presentation sequence

1. **Title and assignment (30 sec):** State the corrected assignment: Authentication and Error Detection across two different networks.
2. **Problem and objectives (1 min):** Explain why a receiver needs to verify the sender, detect corruption, identify message order and know when a message was sent.
3. **Architecture (1 min):** Show Network A / Sender → router or authorized VPN → Network B / Receiver.
4. **Technologies (1 min):** Python, Tkinter, TCP/IP, HMAC-SHA256, PBKDF2, CRC32, UTC timestamps and Wireshark.
5. **Live GUI demonstration (2 min):** Start receiver, send message, show sequence, CRC32 and timestamp, then show receiver validation.
6. **Wireshark (1–2 min):** Apply `tcp.port == 50000`, inspect the TCP conversation and Follow TCP Stream.
7. **Tests and limitations (1 min):** Show actual unit-test output and explain plaintext visibility / lack of encryption.
8. **Conclusion (30 sec):** Recap the three required displayed fields and authentication/error-detection results.

## 2. Live demonstration checklist

- Show the sender and receiver are on different IP subnets.
- Show the router/routed path or approved VPN between them.
- Start Receiver and enter the shared secret.
- Start Wireshark capture.
- Send a test message from Sender.
- Show CRC32 and sequence number at Sender.
- Show HMAC accepted, CRC32 valid, sequence number, timestamp and message at Receiver.
- Inspect TCP/50000 in Wireshark and Follow TCP Stream.
- Explain that the message body is visible because encryption is not part of the corrected assignment.
- Show actual automated test output.

## 3. Viva questions and answers

**1. What is authentication?**  
A process of verifying that a communicating party or message is associated with an entity that possesses valid credentials.

**2. What is HMAC?**  
Hash-based Message Authentication Code. It combines a cryptographic hash function with a secret key to authenticate data and detect unauthorized modification.

**3. Why use HMAC-SHA256?**  
It provides a widely used message authentication mechanism based on SHA-256 and a shared secret.

**4. What is PBKDF2?**  
A password-based key derivation function that applies repeated hashing with a salt to derive a key from a password.

**5. What is a salt?**  
Random data added to key derivation so identical passwords do not produce identical derived keys across different salts.

**6. What is CRC32?**  
A 32-bit cyclic redundancy check used to detect common accidental data corruption.

**7. Is CRC32 secure authentication?**  
No. It is not cryptographic and an attacker can deliberately recompute it. HMAC is used for authentication and integrity.

**8. What is a sequence number?**  
A number assigned to each message to identify its order and help detect missing, duplicate or out-of-order messages.

**9. What is a timestamp?**  
A recorded date and time associated with an event or message. This project uses ISO-8601 UTC timestamps.

**10. Why UTC?**  
UTC provides a common time reference independent of local time zones.

**11. What is clock skew?**  
The difference between the clocks of two systems. Large differences can cause timestamp validation to fail.

**12. What is TCP?**  
Transmission Control Protocol, a connection-oriented transport protocol that provides reliable, ordered byte-stream delivery.

**13. What is an IP address?**  
A logical network address used to identify an interface and route packets.

**14. What is a port?**  
A transport-layer number identifying an application endpoint. This application uses TCP port 50000 by default.

**15. What does Wireshark do?**  
It captures and analyzes network packets and protocol traffic.

**16. What does Follow TCP Stream do?**  
It reconstructs the byte stream exchanged in a TCP conversation.

**17. Are two computers on the same Wi-Fi two different networks?**  
Not necessarily. They are often in the same IP subnet. The demonstration must show different subnets connected through routing or an authorized VPN.

**18. Does this application encrypt the message?**  
No. The corrected assignment requires authentication and error detection, not encryption. The message body is visible in Wireshark.

**19. What happens if the message is modified?**  
CRC32 may detect accidental message corruption; HMAC verification detects unauthorized modification of authenticated packet fields.

**20. What happens if the sequence number is repeated?**  
The receiver rejects duplicate or older numbers. If a higher number arrives after a gap, it accepts the packet and displays how many messages are missing.

**21. Are application sequence numbers the same as TCP sequence numbers?**  
No. The application sequence number identifies the order of messages created by this program. TCP sequence numbers identify byte positions in the TCP stream. Wireshark can show both at different protocol layers.

**22. Why is a shared secret not sent over the network?**  
Sending it would expose the credential. Both endpoints use it locally to derive and verify the authentication code.

**23. Is this production-ready?**  
No. It is an educational prototype. A production system should use TLS 1.3, certificate validation, robust identity/key management, persistent replay protection and secure operational controls.

## 4. Key explanation to remember

- CRC32 = error detection for accidental corruption.
- HMAC-SHA256 = message authentication and cryptographic integrity.
- Sequence number = message ordering / duplicate and gap detection.
- Timestamp = message time and freshness check.
- TCP/IP = communication between network endpoints.
- Wireshark = capture and inspect network traffic.
- Authentication and integrity do not automatically mean encryption.
