# Final Submission and Verification Checklist

Use this list before submitting or presenting. Tick an item only after personally verifying it.

## Assignment and environment
- [ ] Lecturer's final rubric checked, including whether substitution/transposition is still mandatory.
- [ ] Two physical/virtual computers available.
- [ ] Two different operating systems selected and recorded.
- [ ] Python version recorded on both systems.
- [ ] PyCharm project opens on both systems.
- [ ] Separate virtual environment created on each OS.
- [ ] Dependencies installed from requirements.txt on both systems.
- [ ] Tkinter GUI launches on both systems.

## Application behaviour
- [ ] Receiver can start listening on TCP 50000.
- [ ] Sender can connect using receiver's LAN IPv4 address.
- [ ] Message is encrypted before transmission.
- [ ] Receiver gets ciphertext.
- [ ] Correct shared password decrypts original message.
- [ ] Wrong password is rejected.
- [ ] Tampered ciphertext is rejected.
- [ ] Empty message is rejected.
- [ ] Connection error is handled when receiver is unavailable.

## Cross-platform network demonstration
- [ ] Both computers are on a reachable private lab network.
- [ ] Receiver IP address verified.
- [ ] Firewall rule is limited to trusted/private network.
- [ ] Windows-to-Linux or Linux-to-Windows message successfully exchanged.
- [ ] Actual OS versions and test date recorded.

## Wireshark
- [ ] Correct Wi-Fi/Ethernet interface selected.
- [ ] Capture started before message transmission.
- [ ] Display filter tcp.port == 50000 applied.
- [ ] Test phrase sent.
- [ ] Follow TCP Stream inspected.
- [ ] Ciphertext and metadata identified.
- [ ] Plaintext phrase confirmed absent from captured encrypted application payload.
- [ ] Visible metadata (IP, port, sizes, timing) explained.
- [ ] Capture file and screenshots saved.

## Tests and documentation
- [ ] Run python -m unittest -v.
- [ ] Actual test output saved.
- [ ] Manual integration test matrix completed.
- [ ] Project report completed with real results.
- [ ] Architecture and crypto workflow understood.
- [ ] Presentation flow rehearsed.
- [ ] Viva questions rehearsed.
- [ ] No passwords or secret keys committed to GitHub.
- [ ] Limitations and future improvements clearly stated.

## Evidence file suggestions
Create a local folder named evidence/ and store:
- environment_versions.txt
- automated_test_output.txt
- sender_before_send.png
- receiver_ciphertext.png
- receiver_decrypted.png
- wireshark_packet_list.png
- wireshark_tcp_stream.png
- optional_capture.pcapng

Do not upload captures or screenshots containing sensitive personal/network information to a public repository without reviewing and sanitizing them.
