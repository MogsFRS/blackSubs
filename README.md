# BlackSubs

A simple Python tool for subdomain discovery using a custom wordlist.

## Features

- Subdomain discovery using a wordlist.
- Custom wordlist support.
- Default wordlist (`subdomains.txt`).
- HTTPS request testing.
- Simple command-line interface.

## Requirements

- Python 3
- Requests

Install the dependency:

```bash
pip install requests
```

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/BlackSubs.git
```

Enter the project directory:

```bash
cd BlackSubs
```

## Usage

```bash
python blackSubs.py -d example.com
```

By default, BlackSubs looks for a file named `subdomains.txt` in the current directory.

### Using a custom wordlist

```bash
python blackSubs.py -d example.com -l wordlist.txt
```

### Arguments

| Argument | Description |
|---|---|
| `-d`, `--domain` | Target domain |
| `-l`, `--list` | Path to the wordlist |

## Example

```bash
python blackSubs.py -d example.com -l subdomains.txt
```

## Disclaimer

This tool is intended for educational purposes and authorized security testing only.

Always obtain permission before testing domains you do not own.

## Author

Developed as part of my Python and Cybersecurity learning journey.
