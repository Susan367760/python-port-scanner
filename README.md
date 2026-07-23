# 🚀 Multi-threaded Port Scanner & Banner Grabber (Python)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Network%20Scanning-red)
![Networking](https://img.shields.io/badge/TCP/IP-Socket%20Programming-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Project-Completed-success)

A Python-based **multi-threaded port scanner** that demonstrates practical knowledge of **socket programming, TCP/IP networking, multithreading, and banner grabbing**. The application scans a target host, identifies open TCP ports, and attempts to retrieve service banners running on those ports.

---

# 📖 Overview

Port scanning is one of the first steps performed during network reconnaissance. Security professionals use port scanners to discover open ports, identify running services, and evaluate the security posture of systems.

This project demonstrates how Python can automate this process using only built-in libraries.

The scanner:

- Resolves hostnames to IP addresses
- Scans multiple ports simultaneously using threads
- Detects open TCP ports
- Attempts banner grabbing
- Displays results in a clean terminal interface

> **Disclaimer:** This tool is intended **only for educational purposes**. Only scan systems that you own or have explicit permission to test.

---

# ✨ Features

- ✅ Multi-threaded TCP port scanning
- ✅ Banner grabbing
- ✅ Configurable port ranges
- ✅ Configurable number of threads
- ✅ Hostname resolution
- ✅ Lightweight (no third-party libraries)
- ✅ Beginner-friendly Python implementation

---

# 📂 Project Structure

```text
python-port-scanner/
│
├── port_scanner.py
├── README.md
└── screenshots/
      └── port_scanner_output.png
```

---

# 🛠 Requirements

- Python 3.8+

Built entirely with Python's standard library:

- socket
- threading
- queue
- argparse

No installation of additional packages is required.

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Susan367760/python-port-scanner.git
```

Navigate to the project:

```bash
cd python-port-scanner
```

---

# ▶️ Usage

### Scan localhost

```bash
python port_scanner.py 127.0.0.1
```

---

### Scan a custom port range

```bash
python port_scanner.py 127.0.0.1 -s 20 -e 100
```

---

### Increase scanning threads

```bash
python port_scanner.py 127.0.0.1 -t 200
```

---

### Scan a hostname

```bash
python port_scanner.py scanme.nmap.org -s 20 -e 100
```

---

# 📊 Sample Output

```text
=======================================================
      Python Multi-threaded Port Scanner
=======================================================
Target      : 127.0.0.1
IP Address  : 127.0.0.1
Port Range  : 20-100
Threads     : 100
=======================================================

[OPEN] Port 22
       Banner: SSH-2.0-OpenSSH_8.2

[OPEN] Port 80
       Banner: HTTP Service

=======================================================
Scan Complete
=======================================================

Port 22 OPEN
Banner : SSH-2.0-OpenSSH_8.2

Port 80 OPEN
Banner : HTTP Service
=======================================================
```

---

# 📸 Screenshot

After running the scanner, save a screenshot inside the **screenshots** folder as:

```
screenshots/port_scanner_output.png
```

GitHub will automatically display it below.

![Port Scanner Demo](screenshots/port_scanner_output.png)

---

# ⚡ How It Works

```text
                Target Host
                     │
                     ▼
        Resolve Hostname to IP Address
                     │
                     ▼
          Create Queue of Target Ports
                     │
                     ▼
          Launch Multiple Worker Threads
                     │
                     ▼
        Attempt TCP Connection to Each Port
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
     Port Open             Port Closed
          │                     │
          ▼                     ▼
    Attempt Banner          Ignore
       Grabbing
          │
          ▼
   Display Open Ports
          │
          ▼
     Scan Complete
```

---

# 🧠 Networking Concepts Demonstrated

This project demonstrates practical understanding of:

- TCP/IP Networking
- Socket Programming
- Port Scanning
- Banner Grabbing
- Multi-threading
- Hostname Resolution
- Network Reconnaissance
- Command-Line Interfaces (CLI)

---

# 💻 Technologies Used

- Python 3
- Socket Library
- Threading
- Queue
- argparse
- TCP/IP Networking

---

# 🎯 Learning Outcomes

Through this project, I strengthened my understanding of:

- Python socket programming
- Concurrent programming using threads
- Network service discovery
- TCP connection establishment
- Banner grabbing techniques
- Cybersecurity reconnaissance
- Automation using Python

---

# 🚀 Future Improvements

Future versions may include:

- UDP port scanning
- IPv6 support
- Service version detection
- Operating System fingerprinting
- JSON report generation
- CSV report export
- HTML report generation
- Progress bar
- GUI with Tkinter or PyQt
- Integration with Nmap
- Vulnerability lookup using CVE databases
- Real-time scanning dashboard

---

# 🏆 Skills Demonstrated

- Python Programming
- Cybersecurity
- Network Security
- TCP/IP
- Socket Programming
- Multi-threading
- Automation
- CLI Development
- Problem Solving

---

# 📷 Portfolio Project

This project forms part of my cybersecurity portfolio, where I build practical tools to strengthen my skills in:

- Cybersecurity
- Python Automation
- Cloud Computing
- Networking
- Software Development

---

# 👩‍💻 Author

## Susan Maina

Bachelor of Science in Computer Science  
University of the People

### GitHub

https://github.com/Susan367760

### LinkedIn

https://www.linkedin.com/in/mainasusan/

---

# 🤝 Connect With Me

I'm passionate about building solutions in:

- Cybersecurity
- Cloud Computing
- Python Automation
- Network Security
- Software Engineering

Feel free to connect!

- **GitHub:** https://github.com/Susan367760
- **LinkedIn:** https://www.linkedin.com/in/mainasusan/

---

# ⭐ If you found this project helpful...

Please consider giving the repository a **Star ⭐** on GitHub. Feedback and suggestions are always welcome!

---

# 📄 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this project for educational and personal purposes.