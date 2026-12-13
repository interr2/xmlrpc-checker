# xmlrpc Checker by interr

Muhammed Efe (interr) Erdoğan, erdoganefe400@gmail.com

For ExploitsFromHeaven Zine #1: [LINK_HERE]

This is a basic code to check if xmlrpc is left unauthorized.

## How It Works

- It sends a xmlrpc request to website.

- If the website returns "Hello!" from the sayHello method, the site's url is saved.

- If you want a deeper dive into the xmlrpc and the vulnerabilities that come with it, check out the full article here: [LINK_HERE]

## Requirements

- Python

## Installation

```
git clone https://github.com/interr2/xmlrpc-checker.git
```

## Usage

```
python xmlrpc.py {file} {--xmlrpc-file}
```

or python3 on Linux and MacOS

file: File to read potential links.

--xmlrpc-file: File to write unauthorized links. Default is "xmlrpc.txt"

## License

MIT
