# Ping Service - Security Demonstration

A Flask web application that demonstrates **command injection vulnerabilities** and the importance of proper input validation.

## ⚠️ **SECURITY WARNING**
**This application contains intentional security vulnerabilities for educational purposes. DO NOT use this code in production environments.**

## Overview

This is a simple web-based ping service that allows users to ping IP addresses or hostnames through a web interface. The application is intentionally vulnerable to **command injection attacks** to demonstrate why input validation is critical in web applications.

## Features

- **Web Interface**: Clean HTML form for entering IP addresses/hostnames
- **Real-time Results**: Ping results displayed immediately below the input form
- **API Endpoint**: RESTful API endpoint at `/ping` for programmatic access
- **Responsive Design**: Mobile-friendly interface with CSS styling

## Installation & Setup

1. **Prerequisites**:
   ```bash
   # Ensure you have Python 3.6+ installed
   python3 --version
   
   # Install Flask
   pip install flask
   ```

2. **Run the Application**:
   ```bash
   python task1.py
   ```

3. **Access the Application**:
   - Web Interface: `http://127.0.0.1:5001/`
   - API Endpoint: `http://127.0.0.1:5001/ping?ip=8.8.8.8`

## Usage

### Web Interface
1. Navigate to `http://127.0.0.1:5001/`
2. Enter an IP address or hostname (e.g., `8.8.8.8`, `google.com`)
3. Click "Ping" to see the results

### API Usage
```bash
# Using curl
curl "http://127.0.0.1:5001/ping?ip=8.8.8.8"

# Using browser
http://127.0.0.1:5001/ping?ip=google.com
```

## Code Structure

```
├── task1.py          # Main Flask application
├── rabbit.txt        # Demo file for exploitation
└── README.md         # This documentation
```

## Security Vulnerability Demonstration

### The Problem: Command Injection

The application is vulnerable to **command injection** because user input is directly passed to the system shell without sanitization:

```python
# VULNERABLE CODE - Line 13 in task1.py
result = os.popen(f"ping -c 4 {ip}").read()
```

### Exploitation Example

**Malicious Input**:
```
8.8.8.8;echo "\n\n*****\n\n";cat rabbit.txt
```

**What happens**:
1. The input is directly inserted into: `ping -c 4 8.8.8.8;echo "\n\n*****\n\n";cat rabbit.txt`
2. The shell executes multiple commands:
   - `ping -c 4 8.8.8.8` (legitimate ping)
   - `echo "\n\n*****\n\n"` (separator)
   - `cat rabbit.txt` (reveals file contents)

**Result**: The attacker can read arbitrary files on the server, including sensitive configuration files, passwords, or other confidential data.

### Other Potential Exploits

```bash
# Read system files
8.8.8.8; cat /etc/passwd

# List directory contents
8.8.8.8; ls -la

# Check current user
8.8.8.8; whoami

# Network reconnaissance
8.8.8.8; netstat -tulnp

# Execute arbitrary commands
8.8.8.8; rm -rf /tmp/*
```

## Security Fixes

### 1. Input Validation
```python
import re
import ipaddress

def validate_ip_input(user_input):
    """Validate that input is a valid IP address or hostname"""
    # Remove any whitespace
    user_input = user_input.strip()
    
    # Check if it's a valid IP address
    try:
        ipaddress.ip_address(user_input)
        return True, user_input
    except ValueError:
        pass
    
    # Check if it's a valid hostname (alphanumeric, dots, hyphens only)
    if re.match(r'^[a-zA-Z0-9.-]+$', user_input) and len(user_input) <= 255:
        return True, user_input
    
    return False, None
```

### 2. Use subprocess with shell=False
```python
import subprocess

def safe_ping(ip):
    """Safely execute ping command"""
    try:
        result = subprocess.run(
            ['ping', '-c', '4', ip],
            capture_output=True,
            text=True,
            timeout=10,
            shell=False  # Prevents shell injection
        )
        return result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return "Ping timeout"
    except Exception as e:
        return f"Error: {str(e)}"
```

### 3. Whitelist Approach
```python
def whitelist_validation(ip):
    """Only allow specific, safe characters"""
    allowed_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-')
    return all(char in allowed_chars for char in ip)
```

## Educational Objectives

This demonstration teaches:

1. **Command Injection Vulnerabilities**: How unsanitized input can lead to arbitrary command execution
2. **Input Validation**: The critical importance of validating and sanitizing user input
3. **Secure Coding Practices**: Proper methods for executing system commands safely
4. **Defense in Depth**: Multiple layers of security (validation, sandboxing, least privilege)

## Real-World Impact

Command injection vulnerabilities can lead to:
- **Data Breach**: Access to sensitive files and databases
- **System Compromise**: Full control over the server
- **Lateral Movement**: Using compromised server to attack other systems
- **Compliance Violations**: GDPR, HIPAA, PCI-DSS violations
- **Financial Loss**: Downtime, recovery costs, legal fees

## Best Practices for Prevention

1. **Never trust user input** - Always validate and sanitize
2. **Use parameterized commands** - Avoid string concatenation
3. **Implement input validation** - Whitelist allowed characters
4. **Use subprocess with shell=False** - Prevents shell interpretation
5. **Apply least privilege** - Run applications with minimal permissions
6. **Regular security audits** - Code reviews and penetration testing

## Testing the Vulnerability

1. Start the application: `python task1.py`
2. Navigate to: `http://127.0.0.1:5001/`
3. Enter the malicious payload: `8.8.8.8;echo "\n\n*****\n\n";cat rabbit.txt`
4. Observe how the application executes unintended commands
5. See the contents of `rabbit.txt` displayed in the output

## Disclaimer

This application is created solely for educational purposes to demonstrate security vulnerabilities. It should:
- **NOT** be deployed in production environments
- **NOT** be accessible from public networks
- **Only** be used in controlled, educational settings
- **Always** be run in isolated environments (VMs, containers)

## License

This educational material is provided for learning purposes. Use responsibly and ethically.

## Contact

For questions about this security demonstration, please consult your instructor or security team.