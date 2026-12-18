# Janus 

Janus is a multithreaded directory enumeration tool written in Python. It performs concurrent HTTP requests against a target using a supplied wordlist to discover directories and files.

print the result in a colored output

- Green ￫ Between 200 and 299
- Yellow ￫ Between 300 and 399

if verbose mode:

- Red ￫ 400 or higher

The script uses the following syntax:

`python3 janus.py -u URL -w WORDLIST`

or

`./janus.py --url URL --wordlist WORDLIST`

It uses multiple threads for faster execution.

![Code print](Pictures/Janus_test.png)

It supports several command-line flags.

![Help code print](Pictures/janus_help.png)


```
Options

-u, --url         Target URL
-w, --wordlist    Wordlist path
-t, --threads     Number of threads | Default 20
-T, --timeout     Request timeout | Default 10 sec
-v, --verbose     Show message errors
```


## Errors

### Connection
- DNS failure or refused connection

### Timeout
- Server took too long to respond

### Too Many Redirects
- System overload due to a high number of requests

### An unknown Request error

### Status code

- 400 or higher

## Features 

- Multithreaded scanning
- Simple command-line interface
- Clean terminal output

## Requirements
- Python 3.x installed
- requests
- pyfiglet

## Usage

1. Clone the repository:
```bash
    git clone https://github.com/d4vidlinux/JanusEnumeration.git
    cd JanusEnumeration
```

2. Create and activate a virtual environment:
```bash
    python3 -m venv venv
    source venv/bin/activate
```

3. Make the script executable (optional):
```bash
    chmod +x janus.py
```
4. Install the requirements: 
```bash
    pip install -r requirements.txt
```

5. Execute:
```bash
    python janus.py -u http://example.com -w wordlist.txt
```




