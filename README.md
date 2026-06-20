# Python Port Scanner

A simple command-line port scanner built in Python using the `socket` library. 
It checks a range of ports on a target IP address and reports which ones are open.

## How It Works

The script attempts a TCP connection to each port in a given range. 
If the connection succeeds, the port is marked as open. If it fails or times out, 
the port is considered closed.

## How to Run It

```bash
python portscanner.py <target>
```

Example:
```bash
python portscanner.py 127.0.0.1
```

## What I Learned

- How TCP connections and sockets work at a practical level
- How port scanning tools (like Nmap) function at a basic level
- Debugged a real indentation bug in Python where code was unintentionally 
  trapped inside an `else` block, causing a `NameError`
- Tested the scanner against both an external server (where it correctly 
  identified an open HTTP port) and my own local machine (where it correctly 
  found no open ports), confirming the tool gives accurate results

## Disclaimer

This tool is for educational purposes only. Only scan systems you own or 
have explicit permission to scan. Unauthorized scanning of networks may be illegal.
