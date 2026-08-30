# 🌐 Network Lab & Subnetting Tools

A central repository showcasing computer networking tools, subnetting calculations, security protocol analyses, and lab documentation built during my Information Technology studies at UNISA.

---

## 🛠️ Included Tools & Documentation

| File / Folder | Focus Area | Description |
| :--- | :--- | :--- |
| `subnet_calculator.py` | Python / Scripting | CLI tool to calculate network ID, broadcast address, usable IP range, and total hosts. |
| `network_protocols_cheat_sheet.md` | Networking | Quick reference guide for common protocols (TCP/IP, UDP, OSI Layers, WPA2 Security). |
| `lab_topologies/` | Network Design | Diagrams and notes on basic router/switch configurations and VLAN setups. |

---

## 💻 Subnet Calculator Overview (`subnet_calculator.py`)

The included Python script accepts an IPv4 address and CIDR prefix (e.g., `192.168.1.0/24`) and calculates:
- Subnet Mask & Wildcard Mask
- Network Address & Broadcast Address
- First and Last Usable IP Addresses
- Total Usable Host Capacity

### **Usage:**
```bash

## 🔒 Network Security & Protocol Highlights

### **1. OSI Model vs. TCP/IP Stack**
- **Application Layer:** HTTP/HTTPS, DNS, SSH, FTP
- **Transport Layer:** TCP (Connection-oriented, reliable), UDP (Connectionless, fast)
- **Network Layer:** IP Address routing, ICMP
- **Data Link Layer:** MAC Addressing, Switches, VLANs

### **2. Wireless Security (WPA2 / WPA3)**
- **WPA2-Personal:** Uses **AES-CCMP** encryption with pre-shared keys (PSK).
- **Subnetting Best Practice:** Isolating guest Wi-Fi networks onto separate VLANs to prevent unauthorized internal network access.

---

## ✍️ Author
**Milowa Uyazi Yako**  
Second-Year IT Student | Tech-Driven Virtual Assistant  
📧 UyaziYako@gmail.com
python subnet_calculator.py
