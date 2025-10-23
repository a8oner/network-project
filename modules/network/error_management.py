import socket
import time

class ErrorManagement:
    def __init__(self):
        # Track number of errors encountered
        self.error_count = 0

    def test_timeout(self):
        # Test socket timeout settings
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print(f"Default timeout: {s.gettimeout()}")
        s.settimeout(5.0)
        print(f"New timeout: {s.gettimeout()}")
        s.close()

    def test_connection_errors(self):
        # Test various connection error scenarios
        print("Testing connection errors...")
        
        try:
            socket.gethostbyname('invalid.host.name')
        except socket.gaierror as e:
            print(f"Invalid host error: {e}")
            self.error_count += 1
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2.0)
            sock.connect(('localhost', 9999))
        except ConnectionRefusedError as e:
            print(f"Connection refused: {e}")
            self.error_count += 1
        finally:
            sock.close()
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            sock.connect(('192.168.1.999', 80))
        except socket.timeout as e:
            print(f"Timeout error: {e}")
            self.error_count += 1
        except Exception as e:
            print(f"Connection error: {e}")
            self.error_count += 1
        finally:
            sock.close()

    def test_socket_modes(self):
        # Test blocking and non-blocking socket modes
        print("Testing socket modes...")
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setblocking(True)
        sock.settimeout(2.0)
        
        start_time = time.time()
        try:
            sock.connect(('192.168.1.999', 80))
        except socket.timeout:
            elapsed = time.time() - start_time
            print(f"Blocking timeout: {elapsed:.2f}s")
        sock.close()
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setblocking(False)
        
        start_time = time.time()
        try:
            sock.connect(('192.168.1.999', 80))
        except BlockingIOError:
            elapsed = time.time() - start_time
            print(f"Non-blocking failed: {elapsed:.3f}s")
        sock.close()

    def run_comprehensive_test(self):
        # Run all error tests together
        print("Comprehensive error test...")
        self.error_count = 0
        self.test_timeout()
        self.test_connection_errors()
        self.test_socket_modes()
        print(f"Total errors caught: {self.error_count}")

    def run(self):
        # Main menu for error management tests
        print("1. Timeout 2. Connection Errors 3. Socket Modes 4. All Tests")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.test_timeout()
        elif choice == '2':
            self.test_connection_errors()
        elif choice == '3':
            self.test_socket_modes()
        elif choice == '4':
            self.run_comprehensive_test()
        