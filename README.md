# Network Packet Sniffer
Click here: https://github.com/new
A Python-based network packet sniffer that captures, analyzes, and logs network traffic in real time.

## Objective
Capture live network packets, extract protocol and port details, apply basic filtering, and log the data.

## System Requirements
- OS: Windows / Linux / macOS
- Python 3.x
- **Windows Users**: You MUST install [Npcap](https://npcap.com/) for Scapy to capture packets on Windows. Install with "WinPcap API-compatible Mode" enabled (optional but sometimes helpful) or standard Npcap.

## Installation
1. Install requirements:
   ```bash
   pip install scapy
   ```
2. Make sure you run the tool as an Administrator.

## Usage
Run the following command in an Administrator terminal:
```bash
python main.py
```

To run the GUI version:
```bash
python gui.py
```

To run the Web Dashboard:
```bash
python app.py
```
Open your browser and navigate to `http://localhost:5000`.

## Features
- **Real-time Capture**: Sniffs packets on active interfaces.
- **Protocol Analysis**: Extracts TCP, UDP, ICMP, and IP details.
- **Filtering**: Capable of filtering by protocol or port.
- **Logging**: Automatically saves captured packets to `packets.log`.
- **GUI Dashboard**: Optional Tkinter-based interface for visualizing traffic.
