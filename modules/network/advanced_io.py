import socket
import threading
import time

class AdvancedIO:
    def __init__(self):
        # Initialize host and port for advanced I/O operations
        self.host = "localhost"
        self.port = 8800

    def simple_web_server(self):
        # Create a basic HTTP server for testing
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.host, self.port))
        sock.listen(1)
        print(f"Web server at {self.host}:{self.port}")
        
        try:
            # Handle HTTP requests with simple response
            while True:
                client, address = sock.accept()
                request = client.recv(1024).decode()
                # Send basic HTTP response
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\nHello from server!"
                client.send(response.encode())
                client.close()
        except KeyboardInterrupt:
            pass
        finally:
            sock.close()

    def tcp_client_server(self):
        # Demo function showing client-server communication
        def server():
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.bind((self.host, self.port))
            sock.listen(1)
            client, address = sock.accept()
            data = client.recv(1024)
            # Send response back to client
            client.send(b"Hello from server!")
            client.close()
            sock.close()
        
        def client():
            time.sleep(1)  # Wait for server to start
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((self.host, self.port))
            sock.send(b"Hello from client!")
            response = sock.recv(1024)
            print(f"Received: {response.decode()}")
            sock.close()
        
        # Start server and client in separate threads
        server_thread = threading.Thread(target=server, daemon=True)
        server_thread.start()
        
        client_thread = threading.Thread(target=client, daemon=True)
        client_thread.start()
        client_thread.join()

    def run(self):
        # Menu for advanced I/O operations
        print("1. Web Server 2. TCP Client/Server")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.simple_web_server()
        elif choice == '2':
            self.tcp_client_server()
        