# Corrected Assignment — Submission Checklist

Tick an item only after you have actually verified it.

## Assignment requirements
- [ ] Corrected lecturer announcement is the assignment used.
- [ ] Python application launches.
- [ ] Tkinter GUI has Sender and Receiver.
- [ ] Authentication using HMAC-SHA256 works.
- [ ] CRC32 error-detection code is generated and displayed.
- [ ] Application-level message sequence number is generated and displayed (distinguish it from TCP segment sequence numbers in Wireshark).
- [ ] Timestamp is generated and displayed.
- [ ] Receiver validates HMAC, CRC32, sequence and timestamp.
- [ ] Accepted and rejected packets are clearly shown.

## Two-network demonstration
- [ ] Two computers / devices are available.
- [ ] Sender and receiver are on different IP subnets.
- [ ] Router or approved VPN provides a route between networks.
- [ ] Sender can reach receiver IP and TCP port 50000.
- [ ] Firewall allows only the trusted lab source/network.
- [ ] Actual network addresses and topology are recorded.
- [ ] Successful cross-network message exchange is demonstrated.

## Negative tests
- [ ] Wrong shared secret is rejected.
- [ ] Modified message is rejected by CRC32.
- [ ] Modified authenticated metadata is rejected by HMAC.
- [ ] Duplicate / out-of-order sequence is rejected.
- [ ] Forward sequence gaps are detected and displayed.
- [ ] Stale timestamp is rejected.
- [ ] Empty message is rejected.

## Wireshark evidence
- [ ] Capture started on the correct interface.
- [ ] Display filter `tcp.port == 50000` applied.
- [ ] TCP conversation located.
- [ ] Follow TCP Stream inspected.
- [ ] Sender ID, sequence number, timestamp, CRC32 and HMAC fields identified.
- [ ] Explain that message body is visible because encryption is not required by this corrected assignment.
- [ ] Screenshots saved and reviewed for secrets/private information.

## Code and documentation
- [ ] Run `python -m unittest -v`.
- [ ] Actual test output saved.
- [ ] README setup steps followed on both computers.
- [ ] Report completed with actual topology, results and screenshots.
- [ ] Presentation rehearsed.
- [ ] Viva questions reviewed.
- [ ] No shared secret committed to GitHub.

## Suggested evidence folder
Create a local `evidence/` folder:
- `python_version_sender.txt`
- `python_version_receiver.txt`
- `unit_test_output.txt`
- `network_topology.png`
- `sender_gui.png`
- `receiver_verification.png`
- `wireshark_packets.png`
- `wireshark_tcp_stream.png`

Do not fabricate screenshots or test results. Do not publish shared secrets or sensitive network details.
