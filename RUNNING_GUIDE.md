# Complete Installation and Running Guide
## Windows, Ubuntu and other Linux distributions

This guide explains the full process from downloading the repository to running the Sender and Receiver, testing communication, and capturing traffic in Wireshark.

> **Use the corrected assignment only:** this project uses TCP, HMAC-SHA256 message authentication, CRC32 error detection, application-level sequence numbers and UTC timestamps. It does not encrypt message contents.
>
> **Actual entry point:** `main.py`  
> **Actual transport:** TCP  
> **Default port:** `50000`  
> Ignore any instructions referring to UDP, port 5511 or a file named `secure_udp.py`; those do not belong to this repository.

---

## 1. Understand the lab before starting

You need two endpoints on two different routed networks for the full assignment demonstration:

- **Computer B — Receiver:** runs the receiver tab and waits for TCP connections.
- **Computer A — Sender:** runs the sender tab and connects to Computer B.
- **Wireshark:** captures the traffic on an active network interface.

Example topology (replace these example addresses with your real lab addresses):

| Device | Network | Example address |
|---|---|---|
| Sender computer | Network A: `192.168.10.0/24` | `192.168.10.10` |
| Receiver computer | Network B: `192.168.20.0/24` | `192.168.20.10` |
| Router | Routes between A and B | Configured by lab/network administrator |

Two devices connected to the same Wi-Fi/LAN are not, by themselves, proof of operation across two different networks. The two subnets must be connected by a router or an institution-approved VPN.

### What you should have

- Two computers for the full cross-network demonstration. They may both run Windows, both run Linux, or one Windows and one Linux.
- Python 3.10 or later on both computers.
- This repository on both computers.
- Tkinter support for the GUI.
- Wireshark on at least one suitable capture endpoint.
- Permission to use the networks and configure the relevant firewall rules.

You can first test both tabs on one computer for a local smoke test, but localhost testing does not satisfy the two-network requirement.

---

## 2. Download the project from GitHub

Repository: https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger

### Option A — Download ZIP (no Git required)

1. Open the repository link in a browser.
2. Select **Code**.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Open the extracted `Secure-Cross-Platform-Messenger` folder.
6. Confirm that `main.py`, `protocol.py` and `test_protocol.py` are visible.

Repeat this on both computers.

### Option B — Clone using Git

Open PowerShell on Windows or Terminal on Linux and run:

```bash
git clone https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger.git
cd Secure-Cross-Platform-Messenger
```

If Git is not installed, use the ZIP method or install Git from its official distribution.

---

## 3. Windows installation and setup

Follow these steps on each Windows computer.

### Step 3.1 — Open PowerShell in the project folder

In File Explorer, open the extracted project folder. Select the address bar, type `powershell`, then press Enter.

Alternatively, open PowerShell and change directory. Example:

```powershell
cd "$HOME\Downloads\Secure-Cross-Platform-Messenger"
```

Use the actual folder location if you extracted it elsewhere.

### Step 3.2 — Check Python

```powershell
py --version
```

You should see a Python 3 version. If `py` is not recognized, try:

```powershell
python --version
```

If neither command works, install Python 3 from https://www.python.org/downloads/ and enable **Add Python to PATH** during installation. Close and reopen PowerShell, then check the version again.

### Step 3.3 — Create a virtual environment

```powershell
py -m venv .venv
```

A virtual environment isolates this project's Python environment from other projects.

### Step 3.4 — Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation because of the execution policy, do not change the machine-wide policy. You can run the environment's Python directly instead:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

If activation succeeds, the terminal prompt normally displays `(.venv)`.

### Step 3.5 — Check Tkinter

```powershell
python -m tkinter
```

A small Tk window should open. Close that test window. If the module is missing, repair/reinstall Python with Tcl/Tk support enabled.

### Step 3.6 — Install project requirements

This project uses Python's standard library and does not require third-party packages. Still, run:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the requirements file contains no packages, that is intentional.

### Step 3.7 — Run automated tests

```powershell
python -m unittest -v
```

Read the real output. A successful run should end with `OK`; the number of tests is determined by the current test file. Do not record a successful result unless you actually see it.

### Step 3.8 — Launch the application

```powershell
python main.py
```

The desktop application should open with **Sender** and **Receiver** tabs.

Keep the terminal open while using the application. If an error appears, copy the complete traceback for troubleshooting.

---

## 4. Ubuntu Linux installation and setup

Follow these steps on each Ubuntu computer.

### Step 4.1 — Open Terminal in the project folder

In the file manager, open the extracted project directory, right-click an empty area and choose **Open in Terminal** (wording may vary).

Or use `cd` with the actual path, for example:

```bash
cd ~/Downloads/Secure-Cross-Platform-Messenger
```

### Step 4.2 — Update package information

```bash
sudo apt update
```

Enter your Ubuntu account password when prompted. Linux does not display password characters while you type; this is normal.

### Step 4.3 — Install Python, virtual-environment and Tkinter support

```bash
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

Tkinter is a separate OS package on many Linux distributions. Installing `python3-tk` provides the GUI module.

### Step 4.4 — Check Python and Tkinter

```bash
python3 --version
python3 -m tkinter
```

A small Tk test window should appear. Close it.

### Step 4.5 — Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Your prompt should normally show `(.venv)`.

If activation fails, verify that `python3-venv` is installed and that you are in the project directory.

### Step 4.6 — Install requirements

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

No third-party application dependency is expected; Python standard-library modules are used.

### Step 4.7 — Run automated tests

```bash
python -m unittest -v
```

Check the actual result. A successful run ends with `OK`.

### Step 4.8 — Launch the GUI

```bash
python main.py
```

The Sender/Receiver desktop window should appear. Keep Terminal open while the application is running.

---

## 5. Other Linux distributions

The Python application is not limited to Ubuntu. The required components are Python 3, venv support, Tkinter and a graphical desktop session.

Package names and package managers differ by distribution.

### Debian

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

Then follow the Ubuntu virtual-environment, test and launch steps.

### Linux Mint

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

Then follow the Ubuntu steps.

### Fedora

```bash
sudo dnf install -y python3 python3-pip python3-tkinter
```

Create the virtual environment and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

### Arch Linux / Manjaro

```bash
sudo pacman -Syu
sudo pacman -S --needed python tk
```

Then:

```bash
python -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

### Kali Linux

Kali is Debian-based. Install the required packages:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
```

Then:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

If a distribution does not provide a graphical desktop session, Tkinter cannot display its normal desktop window in that terminal session. Use a desktop session or another supported graphical environment. Do not assume that a headless SSH shell can display the GUI.

---

## 6. Optional: open and run the project in PyCharm

PyCharm is an IDE; it does not replace Python or Tkinter. Complete the operating-system setup above first.

1. Install and open PyCharm.
2. Choose **Open**.
3. Select the repository folder containing `main.py`.
4. Wait for project indexing to finish.
5. Open **Settings** (Windows/Linux: usually **File → Settings**).
6. Navigate to **Project → Python Interpreter**.
7. Choose **Add Interpreter → Add Local Interpreter → Virtualenv** or select the existing interpreter.
8. Select the project's interpreter:
   - Windows: `.venv\Scripts\python.exe`
   - Linux: `.venv/bin/python`
9. Apply the interpreter selection.
10. Open the PyCharm Terminal and run:

```bash
python -m unittest -v
python main.py
```

On Windows PowerShell, use the Windows commands if the terminal is PowerShell.

You can also right-click `main.py` in the Project panel and select **Run 'main'**. If the GUI does not appear, check the Run console for the actual error and confirm that PyCharm selected the correct interpreter.

---

## 7. Start the Receiver

Do this on **Computer B**, the computer in Network B.

1. Confirm the project is installed and tested on Computer B.
2. Start the application with `python main.py`.
3. Select the **Receiver** tab.
4. Confirm the port is `50000`.
5. Enter a strong lab shared secret of at least 12 characters.
6. Keep this secret private. Do not put it in screenshots, source code or GitHub.
7. Click **Start Listening**.
8. Confirm the GUI indicates that the receiver is listening.
9. Keep the application open.

The receiver listens on the computer's network interfaces. The sender must use an IP address reachable from its network, not `127.0.0.1` or `localhost` for a remote computer.

### Find the Receiver IP address

**Windows:**

```powershell
ipconfig
```

Find the active Wi-Fi or Ethernet adapter and note its IPv4 address.

**Ubuntu/Linux:**

```bash
ip addr
ip route
```

Find the address assigned to the active network interface. Do not use the loopback address `127.0.0.1` for another computer.

---

## 8. Configure the receiver firewall safely

Only allow the trusted sender/lab network to connect to TCP port 50000. Use the real sender subnet, not the example subnet below.

### Windows Defender Firewall

1. Open **Windows Defender Firewall with Advanced Security**.
2. Select **Inbound Rules**.
3. Select **New Rule**.
4. Choose **Port**.
5. Choose **TCP** and enter specific local port `50000`.
6. Choose **Allow the connection**.
7. Select only the network profile used by your trusted lab.
8. Give the rule a name such as `Coursework TCP Receiver 50000`.
9. Open the rule's **Properties → Scope** tab.
10. Under **Remote IP address**, select **These IP addresses** and add the sender's exact IP or trusted lab subnet.
11. Save the rule.

Do not disable Windows Firewall to make the demo work.

### Ubuntu/Linux with UFW

Check whether UFW is active:

```bash
sudo ufw status
```

If it is active, allow only the sender's actual IP (replace the example address):

```bash
sudo ufw allow from 192.168.10.10 to any port 50000 proto tcp
sudo ufw status
```

For a controlled lab subnet, use the actual authorized subnet instead of the single-host address:

```bash
sudo ufw allow from 192.168.10.0/24 to any port 50000 proto tcp
```

Do not enable UFW remotely without understanding the existing SSH/network rules; you could lock yourself out. Remove the temporary rule after the lab:

```bash
sudo ufw delete allow from 192.168.10.10 to any port 50000 proto tcp
```

Use the exact rule you created when removing it.

---

## 9. Connect the Sender

Do this on **Computer A**, the computer in Network A.

1. Start the application: `python main.py`.
2. Select the **Sender** tab.
3. Enter Computer B's reachable IP address.
4. Enter port `50000`.
5. Enter a Sender ID, for example `Student-Sender`.
6. Enter exactly the same shared secret configured on the Receiver.
7. Type a short test message.
8. Click **Calculate CRC32 and Authenticate + Send**.
9. Review the sequence number, CRC32 code and timestamp shown by the Sender.
10. Switch to Computer B and inspect the Receiver log.

Do not send the shared secret as part of the message.

### Expected behaviour (illustrative, not test evidence)

The Receiver should report an accepted packet when:
- HMAC authentication succeeds.
- CRC32 matches the received message.
- Sequence number is valid.
- Timestamp is within the allowed clock-skew window.

The GUI should display the sender, source IP, sequence number, timestamp, CRC32 status and message. Exact wording/layout depends on the program version.

---

## 10. Verify network connectivity before sending

Only perform these checks after the Receiver is listening.

### Windows Sender

```powershell
Test-NetConnection <RECEIVER_IP> -Port 50000
```

Replace `<RECEIVER_IP>` with the actual receiver address. Look for:

```text
TcpTestSucceeded : True
```

This confirms TCP reachability to that host and port; it does not by itself prove the assignment's application-level authentication works.

### Linux Sender

```bash
nc -vz <RECEIVER_IP> 50000
```

If `nc` is not installed, install the appropriate netcat package using your distribution's package manager, or use another approved TCP connectivity diagnostic.

Also inspect routing:

```bash
ip route
```

If the connection fails, check the receiver IP, route between subnets, receiver listening state and scoped firewall rule. Do not expose the receiver publicly as a workaround.

---

## 11. Run a local smoke test (optional)

If only one computer is available temporarily:

1. Launch `python main.py`.
2. Start the Receiver tab on port `50000`.
3. Open the Sender tab in the same application.
4. Use `127.0.0.1` as the receiver address.
5. Enter the same shared secret in both tabs.
6. Send a test message.

This checks basic application flow on one machine. It does **not** demonstrate two different networks and must not be presented as the completed cross-network requirement.

---

## 12. Wireshark capture on Windows or Linux

Install Wireshark using its official download/package instructions. On Linux, packet capture may require approved capture permissions. Follow your institution's policy; do not run unrelated commands with elevated privileges unnecessarily.

1. Open Wireshark.
2. Select the active Wi-Fi or Ethernet interface carrying the lab traffic.
3. Start capture.
4. Enter this display filter:

```text
tcp.port == 50000
```

5. Send a message from Computer A.
6. Confirm packets appear.
7. Select a packet from the conversation.
8. Right-click and select **Follow → TCP Stream**.
9. Inspect the JSON packet fields, including `sender_id`, `sequence_number`, `timestamp_utc`, `crc32`, `hmac_sha256` and `message`.
10. Save a capture file (`.pcapng`) and screenshots if required by the lecturer.

**Security interpretation:** The message content is visible because this assignment's implementation does not encrypt the payload. HMAC authenticates packet data; CRC32 detects accidental corruption. Neither is encryption. Avoid including the shared secret in screenshots or reports.

---

## 13. Demonstrate the three required fields

| Assignment item | Where to show it | What to explain |
|---|---|---|
| Sequence Numbers | Sender/Receiver GUI and JSON `sequence_number` | Application message counter; increases for each message in a sender session |
| Error Detection Codes | CRC32 value and validation status | Sender calculates CRC32; receiver recalculates and compares |
| Timestamps | GUI and JSON `timestamp_utc` | UTC time attached by sender; receiver checks timestamp freshness |

Wireshark also displays TCP segment sequence numbers. Explain that those are transport-layer byte-stream counters, not the application's message sequence number.

---

## 14. Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| `python` not found on Windows | Python not installed or PATH not set | Try `py --version`; install Python and reopen terminal |
| `python3` not found on Linux | Python package missing | Install Python 3 using the distribution package manager |
| `No module named tkinter` | Tkinter OS package missing | Ubuntu/Debian/Kali: install `python3-tk`; Fedora: `python3-tkinter`; Arch: `tk` |
| Virtual environment creation fails | venv support missing | Ubuntu/Debian/Kali: install `python3-venv` |
| PowerShell blocks activation | Execution policy | Use `.venv\Scripts\python.exe` directly |
| GUI does not open | No desktop session or Tkinter missing | Run `python -m tkinter`; use a graphical desktop |
| Connection refused | Receiver not listening or wrong port | Start Receiver; confirm TCP port 50000 |
| Connection timeout | Firewall or routing problem | Check route, subnet, IP and scoped firewall |
| HMAC fails | Shared secrets differ or packet fields changed | Enter the exact same secret at both ends |
| CRC32 mismatch | Message/data differs from calculated code | Re-send and inspect the received packet |
| Sequence rejected | Duplicate or out-of-order message | Start a clean sender/receiver session and test again |
| Timestamp rejected | System clocks differ or packet is too old | Synchronize both computers' clocks |
| Wireshark shows nothing | Wrong interface or filter | Capture on active interface; use `tcp.port == 50000` |

---

## 15. Evidence to collect for submission

Save real evidence in a local folder named `evidence/`:

- [ ] Screenshot of repository files.
- [ ] Python version on Computer A.
- [ ] Python version on Computer B.
- [ ] Actual output of `python -m unittest -v`.
- [ ] Receiver GUI showing listening state.
- [ ] Sender GUI showing the sequence number, CRC32 and timestamp.
- [ ] Receiver GUI showing authentication/error-detection results.
- [ ] Actual network topology with both different subnets and router/VPN path.
- [ ] Actual connectivity check output.
- [ ] Wireshark packet list with `tcp.port == 50000`.
- [ ] Follow TCP Stream view.
- [ ] Completed project report and presentation notes.

Never fabricate test results, screenshots, network addresses or successful demonstrations. Hide shared secrets and any sensitive network details before sharing evidence.

---

## 16. Security notes and limitations

- This is a controlled educational prototype, not a production messaging system.
- It does not encrypt message content; Wireshark can inspect the payload.
- HMAC-SHA256 authenticates message data using a shared secret; it is not account login.
- CRC32 detects accidental changes but is not a cryptographic security mechanism.
- Sequence tracking is held in receiver memory and resets when the receiver restarts.
- Timestamp checking depends on reasonably synchronized system clocks.
- Use only networks and devices you own or are explicitly authorized to test.
- Do not expose the application directly to the public internet or configure public port forwarding for this assignment.
- A production system would need a reviewed protocol, TLS 1.3 with certificate validation, secure key management, replay protection and operational monitoring.

## 17. Final run commands quick reference

### Windows PowerShell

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

### Ubuntu / Debian / Kali

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-tk
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

### Fedora

```bash
sudo dnf install -y python3 python3-pip python3-tkinter
python3 -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

### Arch Linux / Manjaro

```bash
sudo pacman -Syu
sudo pacman -S --needed python tk
python -m venv .venv
source .venv/bin/activate
python -m unittest -v
python main.py
```

---

**Project repository:** https://github.com/manyusialphonce/Secure-Cross-Platform-Messenger
