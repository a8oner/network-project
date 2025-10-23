import socket
import threading
import time

class EchoTest:
    def __init__(self):
        # Set default host and port for echo testing
        self.host = "localhost"
        self.port = 12345

    def tcp_server(self):
        # Create TCP socket for echo server
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.host, self.port))
        sock.listen(1)
        print(f"Server at {self.host}:{self.port}")
        
        try:
            # Main server loop - accept connections and echo data back
            while True:
                client, address = sock.accept()
                data = client.recv(1024)
                if data:
                    # Echo the received data back to client
                    client.send(data)
                client.close()
        except KeyboardInterrupt:
            pass
        finally:
            sock.close()

    def tcp_client(self, message="Hello"):
        # Create client socket and connect to server
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            sock.connect((self.host, self.port))
            sock.send(message.encode())
            response = sock.recv(1024)
            # Check if echo response matches original message
            return response.decode() == message
        except:
            return False
        finally:
            sock.close()

    def run_test(self):
        # Start server in background thread and test connection
        server_thread = threading.Thread(target=self.tcp_server, daemon=True)
        server_thread.start()
        time.sleep(1)  # Wait for server to start
        return self.tcp_client()

    def run(self):
        # Menu for echo test options
        print("1. Server 2. Client 3. Test")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.tcp_server()
        elif choice == '2':
            msg = input("Message: ").strip() or "Hello"
            self.tcp_client(msg)
        elif choice == '3':
            self.run_test()
        