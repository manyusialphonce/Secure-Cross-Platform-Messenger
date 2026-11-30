# Network Lab Execution Record

**Project:** Secure Cross-Platform Messenger  
**Assignment:** Authentication and Error Detection across two different networks  
**Record date:** 2026-11-30  
**Status:** PARTIAL — application communication verified; routed two-subnet communication not yet verified.

## 1. Purpose

This record captures the practical results actually observed during the lab. It distinguishes successful application testing from the still-incomplete requirement to demonstrate communication across two different IP networks.

## 2. Application test already completed

The application was run with these roles:

- Sender: native Kali Linux, interface `wlan0`, IPv4 address `192.168.1.16/24`.
- Receiver: Kali Linux virtual machine, interface `eth0`, IPv4 address `192.168.1.7/24`.
- TCP port: `50000`.

Both endpoints were on `192.168.1.0/24`. The sender successfully delivered a message to the receiver. The receiver displayed:

- Status: ACCEPTED
- HMAC authentication: VALID
- CRC32 error detection: VALID
- Sender ID: `Student-Sender`
- Source IP: `192.168.1.16`
- Sequence number: `3`
- Sequence gap: `2` missing message(s)
- Timestamp (UTC): `2026-11-30T17:24:02.198+00:00`
- CRC32: `2ae81b01`
- Message: `hello how are you doing`

This is evidence that the application exchanged and validated a message between the two endpoints. The sequence gap indicates that the receiver expected a lower next sequence number; it does **not**, by itself, prove that packets were lost on the network.

### Important limitation

The two IP addresses above belong to the same subnet, `192.168.1.0/24`. Different devices or operating systems do not automatically mean different networks. Therefore, this successful test does **not** yet satisfy or prove the assignment's two-different-networks requirement.

## 3. VirtualBox second-adapter work

A second VirtualBox network adapter was enabled and attached to an Internal Network named `SECURITY-LAB`.

The Kali VM then showed these interfaces:

- `eth0`: connected to the original network and successfully restored to `192.168.1.7/24`.
- `eth1`: the additional interface; Linux reported it as `UP` / `LOWER_UP`, but it had no IPv4 address in the captured output.

The original `eth0` connection was restored with NetworkManager:

```bash
sudo nmcli device connect eth0
ip -4 addr show dev eth0
```

The verified result was `192.168.1.7/24` on `eth0`.

The second interface was not successfully configured with its intended static address. A connection profile named `ethernet-1` was accidentally created with an incomplete command. The later modification and activation of that profile were not confirmed. Treat the `eth1` configuration as **incomplete**; do not assume that `10.10.10.2/24` is configured.

## 4. Current verification status

| Item | Status | Evidence / note |
|---|---|---|
| Tkinter sender/receiver application starts | Previously demonstrated | GUI used on Kali |
| TCP listener on port 50000 | Verified | Receiver showed listening |
| Sender-to-receiver message delivery | Verified | Receiver accepted a message |
| HMAC-SHA256 verification | Verified | Receiver showed VALID |
| CRC32 verification | Verified | Receiver showed VALID |
| Sequence number displayed | Verified | Receiver displayed sequence 3 |
| UTC timestamp displayed | Verified | Receiver displayed timestamp |
| Endpoints on different IP subnets | Not verified | Earlier endpoints were both in 192.168.1.0/24 |
| Static IPv4 on second VM interface | Incomplete | eth1 was UP but had no IPv4 address |
| Routing between two subnets | Not configured / not verified | No successful routed-path test recorded |
| Application message across two routed subnets | Not verified | Must be tested after routing is established |
| Wireshark capture | Optional supporting evidence | Not a stated core deliverable in the corrected assignment |

## 5. Required remaining lab work

1. Confirm the VirtualBox adapter mapping and preserve the working `eth0` connection.
2. Assign a static address to `eth1` on `SECURITY-LAB`.
3. Provide a second endpoint on that Internal Network (for example, a second VM) or configure a valid router between the two subnets.
4. Configure and verify routing in both directions. Merely assigning two IP subnets to interfaces on one VM does not establish a working end-to-end two-network test.
5. Verify reachability with route inspection and ping where appropriate.
6. Start the receiver on the destination endpoint and send an application message across the routed path.
7. Capture the actual receiver output showing HMAC, CRC32, sequence number and timestamp.
8. Update this record and the project report with the real topology, addresses and test evidence.

## 6. Safety and configuration notes

- Use only devices and networks owned by the student or explicitly authorized for the lab.
- Do not publish shared authentication secrets, private keys, or sensitive network credentials.
- Do not disable the host firewall as a troubleshooting shortcut; create narrowly scoped rules for the lab if needed.
- VirtualBox adapter settings and NetworkManager connection profiles are local machine configuration. They are not automatically included in a Git repository. This document records the reproducible steps and observed results; it does not export or apply those local settings.
- Do not describe the assignment as fully verified until the end-to-end message exchange across two distinct routed subnets succeeds.

## 7. Conclusion

The Python application has successfully demonstrated message authentication, CRC32 error detection, sequence numbering and timestamp display over TCP. The practical test so far used two endpoints on the same `192.168.1.0/24` subnet. The separate-network topology is still being configured and requires a routed end-to-end test before the assignment can be marked fully complete.
