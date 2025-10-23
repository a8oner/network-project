# CEN437 - Network Programming

A comprehensive network diagnostic and tool package demonstrating socket programming, network diagnostics, time synchronization, and error management.

## 📋 Project Overview

This project implements a complete network diagnostic tool with multiple modules for testing and analyzing network functionality. It was developed as part of the CEN437 - Network Programming course.

## 🏗️ Project Structure

```
network-project/
├── main.py                    # Main application entry point
├── test_project.py           # Comprehensive test suite
├── run_example.py            # Example usage demonstrations
├── requirements.txt           # Python dependencies
├── machine_info.json         # Generated machine information
├── README.md                 # This documentation
└── modules/                  # Modular component directory
    ├── config.py             # Configuration constants
    ├── logging_config.py     # Logging setup
    ├── network/              # Network-related modules
    │   ├── simple_chat.py    # Client/server chat application
    │   ├── echo_test.py      # TCP echo server/client testing
    │   ├── sntp_client.py    # NTP time synchronization
    │   ├── error_management.py # Socket error handling
    │   ├── advanced_io.py    # Advanced I/O operations
    │   └── proxy_server.py   # HTTP proxy server
    ├── system/               # System information modules
    │   ├── machine_info.py   # System and network information
    │   └── threading_examples.py # Multi-threading demonstrations
    └── utils/                # Utility functions
        └── common.py         # Common helper functions
```

## 🚀 Features

### Network Modules
- **Simple Chat**: Real-time client/server chat application with threading
- **Echo Test**: TCP echo server and client for connectivity testing
- **SNTP Client**: Network time synchronization with NTP servers
- **Error Management**: Comprehensive socket error handling and testing
- **Advanced I/O**: HTTP web server and advanced socket operations
- **Proxy Server**: HTTP proxy server with backend forwarding

### System Modules
- **Machine Info**: System information, network interfaces, and hostname resolution
- **Threading Examples**: Multi-threaded server and client demonstrations

## 🛠️ Installation

### System Requirements
- **Python**: 3.7 or higher
- **Operating System**: Windows, Linux, or macOS
- **Network**: Internet connection required for SNTP and some tests
- **Memory**: Minimum 512MB RAM
- **Disk Space**: 50MB free space

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   # If using git
   git clone https://github.com/a8oner/network-project
   cd network-project
   
   # Or download and extract the ZIP file
   ```

2. **Install Python Dependencies**
   ```bash
   # Install required packages
   pip install -r requirements.txt
   
   # Or install individually
   pip install psutil>=5.9.0
   pip install ntplib>=0.4.0
   ```

3. **Verify Installation**
   ```bash
   python --version  # Should show Python 3.7+
   python main.py    # Test if the application starts
   ```

## 🎯 Usage

### Quick Start
```bash
# Run the main application
python main.py

# Run comprehensive tests
python test_project.py

# Run example demonstrations
python run_example.py
```

### Main Application Menu
The application provides an interactive menu with the following options:

1. **Machine Information**: Display system info, test remote hosts
2. **Echo Test**: Test network connectivity with echo servers
3. **SNTP Time Sync**: Synchronize time with NTP servers
4. **Simple Chat**: Basic chat application
5. **Error Management**: Test socket errors and configurations
6. **Threading Examples**: Basic threading demonstrations
7. **Advanced I/O**: Simple web server and async examples
8. **Proxy Server**: Proxy server implementation

### Module Usage Examples

#### Machine Information Module
```bash
# Get basic system information
python -c "from modules.system.machine_info import MachineInfo; MachineInfo().get_basic_info()"

# Test remote host resolution
python -c "from modules.system.machine_info import MachineInfo; MachineInfo().get_remote_info('google.com')"
```

#### Echo Test Module
```bash
# Start echo server
python -c "from modules.network.echo_test import EchoTest; EchoTest().tcp_server()"

# Test echo client
python -c "from modules.network.echo_test import EchoTest; EchoTest().tcp_client('Hello World')"
```

#### SNTP Time Synchronization
```bash
# Get time from NTP server
python -c "from modules.network.sntp_client import SNTPClient; SNTPClient().get_ntp_time('pool.ntp.org')"
```

## 🧪 Testing

### Run All Tests
```bash
python test_project.py
```

### Individual Module Tests
```bash
# Test machine information
python -c "from test_project import test_machine_info; test_machine_info()"

# Test echo functionality
python -c "from test_project import test_echo_test; test_echo_test()"

# Test SNTP client
python -c "from test_project import test_sntp_client; test_sntp_client()"

# Test error management
python -c "from test_project import test_error_management; test_error_management()"
```

### Expected Test Results
```
Network Programming Project - Test Suite
============================================================
MACHINE INFORMATION TEST
==================================================
Hostname: your-computer-name
IP: 192.168.1.100
System Info:
  platform: Windows-10-10.0.19041-SP0
  system: Windows
  release: 10
  python_version: 3.9.7
Machine Information test completed

ECHO TEST
==================================================
Echo Test completed successfully

SNTP CLIENT TEST
==================================================
NTP: 2024-01-15 10:30:45
Local: 2024-01-15 10:30:44
Diff: 0.500s
Status: SYNCHRONIZED
SNTP Client test completed

ERROR MANAGEMENT TEST
==================================================
Default timeout: None
New timeout: 5.0
Testing connection errors...
Invalid host error: [Errno 11001] getaddrinfo failed
Connection refused: [Errno 10061] No connection could be made
Timeout error: timed out
Error Management test completed

============================================================
TEST RESULTS SUMMARY
============================================================
Machine Information    PASS
Echo Test             PASS
SNTP Client           PASS
Error Management      PASS
============================================================
Passed Tests: 4/4
Success Rate: 100.0%
============================================================
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Import Errors
**Problem**: `ModuleNotFoundError: No module named 'psutil'`
**Solution**: 
```bash
pip install psutil ntplib
```

#### 2. Permission Errors
**Problem**: `PermissionError: [Errno 13] Permission denied`
**Solution**: Run as administrator (Windows) or with sudo (Linux/Mac)

#### 3. Port Already in Use
**Problem**: `OSError: [Errno 98] Address already in use`
**Solution**: 
```bash
# Find and kill process using the port
netstat -ano | findstr :12345  # Windows
lsof -i :12345                  # Linux/Mac
```

#### 4. Network Connection Issues
**Problem**: SNTP client fails to connect
**Solution**: 
- Check internet connection
- Try different NTP servers
- Check firewall settings

#### 5. Python Version Issues
**Problem**: `SyntaxError` or compatibility issues
**Solution**: 
```bash
python --version  # Should be 3.7+
# If not, install Python 3.7+ from python.org
```

### Debug Mode
Enable debug output by setting environment variable:
```bash
# Windows
set DEBUG=1
python main.py

# Linux/Mac
DEBUG=1 python main.py
```

## 📸 Screenshots

### Main Application Interface
![Main Menu](screenshots/main_menu.png)
*Main application menu showing all available modules (1-9)*

### Machine Information Module
![Machine Info](screenshots/machine_info.png)
*System information display showing hostname, IP address, and system details*

### Echo Test Module
![Echo Test](screenshots/echo_test.png)
*Echo test module demonstrating client-server communication with custom messages*

### SNTP Time Synchronization
![SNTP Test](screenshots/sntp_test.png)
*SNTP client showing time synchronization with NTP servers and status comparison*

### Test Results
![Test Results](screenshots/test_results.png)
*Comprehensive test suite showing successful execution of all modules*

### Error Management Module
![Error Management](screenshots/error_management.png)
*Error management module demonstrating timeout settings and connection error handling*

## 📊 Technical Details

### Architecture
- **Modular Design**: Each component is independently testable
- **Socket Programming**: TCP and UDP socket implementations
- **Threading**: Multi-threaded server and client examples
- **Error Handling**: Comprehensive exception management
- **Network Protocols**: HTTP, NTP, and custom protocols

### Performance
- **Memory Usage**: ~10-50MB depending on modules
- **CPU Usage**: Minimal when idle, moderate during network operations
- **Network**: Low bandwidth usage, suitable for testing

### Security Considerations
- **Local Testing**: All modules run on localhost by default
- **Port Usage**: Uses non-privileged ports (12345, 12346, 8800, 9000, 9001)
- **No External Dependencies**: Except for NTP time synchronization

## 📝 Development Notes

### Code Structure
- **Object-Oriented**: Each module is a class with clear interfaces
- **Error Handling**: Try-catch blocks with informative error messages
- **Documentation**: Inline comments explaining functionality
- **Testing**: Comprehensive test suite for all modules


## 👨‍💻 Author Information

**Course**: CEN437 - Network Programming
**Institution**: Çukurova University  
**Student**: Azat Öner  
**Student ID**: 2020556048  
**Email**: 2020556048@ogr.edu.cu.tr  
**Submission Date**: 24.10.2025  
**GitHub**: [@a8oner](https://github.com/a8oner)

## 📄 License

This project is developed for educational purposes as part of the CEN437 - Network Programming course. All code is original work demonstrating socket programming concepts and network diagnostic techniques.

---

**Note**: This project demonstrates fundamental network programming concepts and should be used for educational purposes only. Always ensure you have proper permissions before testing network functionality on external systems.