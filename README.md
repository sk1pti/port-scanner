# Port Scanner

Scan ports on a target host.

## Features

- 🔍 Scan common ports
- ⚡ Fast async scanning
- 📊 Service detection
- 🏷️ Port range support
- 📋 Export results

## Usage

```bash
# Scan common ports
scan example.com

# Scan specific ports
scan example.com --ports 80,443,8080

# Port range
scan example.com --range 1-1000

# Verbose output
scan example.com --verbose

# Export results
scan example.com --output results.json
```

## Install

```bash
pip install port-scanner
```

## License

MIT
