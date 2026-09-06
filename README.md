# Ariadne 🧵

> **A thread that guides automation through PortSwigger Web Security Academy labs using Python.**

A Python-based collection of scripts for automating PortSwigger Web Security Academy labs.

Provide a lab URL, navigate to the corresponding vulnerability directory, customize the required payload parameters, and execute the exploit.

## Usage

```bash
python broken-access-control-unprotected-admin/main.py <Lab-URL>
```

## Structure

```text
ariadne/
├── SQL Injection/
├── Cross-Site Scripting/
├── Authentication/
├── Access Control/
├── CSRF/
├── SSRF/
└── ...
```

Each directory contains Python scripts for the corresponding vulnerability and lab solutions.

## Disclaimer

For educational purposes and authorized security testing only.
