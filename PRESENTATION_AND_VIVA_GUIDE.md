# Presentation and Viva Guide

## Suggested 8–10 minute presentation

### 1. Introduction (1 minute)
"This project demonstrates secure message transmission between two computers running different operating systems. The sender encrypts the message before transmission. The receiver authenticates and decrypts it. Wireshark is used to inspect the network traffic."

### 2. Objectives and requirements (1 minute)
Explain the Python GUI, sender/receiver, encryption/decryption, two operating systems, TCP network communication and Wireshark.

### 3. Architecture and cryptography (2 minutes)
Explain the flow:
1. Sender enters plaintext and a shared passphrase.
2. PBKDF2-HMAC-SHA256 derives a 256-bit key using a random salt.
3. AES-256-GCM encrypts and authenticates the message with a fresh nonce.
4. Salt, nonce and ciphertext are encoded in a JSON payload.
5. TCP sends the payload to the receiver.
6. Receiver enters the same passphrase, derives the same key, authenticates and decrypts.
7. Plaintext is displayed only if authentication succeeds.

### 4. Live cross-platform demonstration (2–3 minutes)
1. Identify Computer A and its OS.
2. Identify Computer B and its OS.
3. Start Receiver on Computer B.
4. State receiver IP and TCP port 50000.
5. Start Sender on Computer A.
6. Send a unique demo phrase.
7. Enter the same shared passphrase on the receiver and decrypt.
8. Demonstrate wrong-password rejection.
Never show the shared password on screen or in screenshots.

### 5. Wireshark demonstration (1–2 minutes)
1. Start capture on the active interface.
2. Apply `tcp.port == 50000`.
3. Send another unique test phrase.
4. Follow the TCP stream.
5. Point out JSON metadata and Base64 ciphertext.
6. Explain that the plaintext phrase is not present in the encrypted payload, while IP addresses, ports, sizes and timing remain observable.

### 6. Testing, limitations and conclusion (1 minute)
Show actual automated test output. Explain that AES-GCM provides confidentiality and integrity, but this prototype lacks public-key exchange, peer identity verification, forward secrecy and replay protection.

## Likely viva questions and concise answers

**1. What is encryption?**  
Encryption transforms readable plaintext into ciphertext using a cryptographic algorithm and key.

**2. What is decryption?**  
Decryption recovers plaintext from ciphertext using the correct key and required parameters.

**3. Why encrypt before sending?**  
To prevent someone observing the network traffic from reading the message content.

**4. What is AES-256-GCM?**  
AES with a 256-bit key in Galois/Counter Mode. It provides authenticated encryption: confidentiality and integrity/authenticity of the encrypted data.

**5. Why use PBKDF2?**  
It derives a cryptographic key from a human-entered passphrase using a salt and repeated HMAC-SHA256 operations, making password guessing more expensive.

**6. What is a salt?**  
A random, non-secret value used in key derivation so identical passwords do not produce the same derived key across messages.

**7. What is a nonce?**  
A value used once with a given key. GCM requires nonce uniqueness for each encryption under the same key.

**8. Why does the receiver need the same password?**  
Both sides independently derive the same AES key from the shared password and the transmitted salt.

**9. Is the password sent over the network?**  
No. The sender transmits the salt, nonce and ciphertext, not the password or derived key.

**10. Why use TCP?**  
TCP provides a reliable, ordered byte stream. The application adds a 4-byte length prefix so the receiver knows how many bytes form one message.

**11. What is an IP address?**  
A network-layer address used to identify a device/interface on an IP network.

**12. What is a port?**  
A transport-layer number that identifies the destination application/service on a host. This project uses TCP port 50000 by default.

**13. What is Wireshark?**  
A packet analyzer used to capture and inspect network traffic.

**14. What can Wireshark see even though the message is encrypted?**  
Network metadata such as source/destination IPs, TCP ports, packet lengths, timing and connection behaviour. The encrypted payload remains unreadable without the key.

**15. Is Base64 encryption?**  
No. Base64 is an encoding scheme. AES-GCM performs the encryption.

**16. What happens if the receiver uses the wrong password?**  
Key derivation produces a different key; GCM authentication fails and plaintext is not released.

**17. What happens if ciphertext is modified?**  
The GCM authentication tag check fails, so decryption is rejected.

**18. What is the difference between confidentiality and integrity?**  
Confidentiality prevents unauthorized reading. Integrity detects unauthorized modification.

**19. Is this production-ready?**  
No. It is a coursework prototype. It lacks authenticated key exchange, peer identity verification, forward secrecy, replay protection and a production security review.

**20. What is a substitution cipher?**  
A classical cipher that replaces each plaintext symbol with another symbol according to a mapping, such as Caesar shift. It is not secure against modern attacks.

**21. Why use AES rather than Caesar cipher for the network message?**  
AES-GCM is a modern cryptographic construction designed for confidentiality and integrity. Caesar has a tiny key space and is trivially broken. If the lecturer specifically mandates a classical cipher, clarify whether it must be the actual network cipher or a separate educational demonstration.

**22. What is the CIA triad?**  
Confidentiality, Integrity and Availability. This project primarily demonstrates confidentiality and integrity of message content; availability is not guaranteed.

## Before presenting
- Test both machines and both OSes before class.
- Confirm they are on a reachable network.
- Confirm firewall allows TCP 50000 on the private profile.
- Keep a second demo phrase ready.
- Keep Wireshark open and the correct interface selected.
- Hide shared passwords and private network details in public screenshots.
- Keep actual test output and screenshots available.
- Prepare a short recorded backup only if permitted; do not present it as a live test.
