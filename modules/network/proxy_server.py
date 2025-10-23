import socket
import threading
import time

class ProxyServer:
    def __init__(self):
        # Proxy server configuration
        self.proxy_host = "localhost"
        self.proxy_port = 9000
        self.backend_port = 9001

    def backend_server(self):
        # Create backend server for proxy
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.proxy_host, self.backend_port))
        sock.listen(1)
        print(f"Backend server at {self.proxy_host}:{self.backend_port}")
        
        try:
            while True:
                conn, addr = sock.accept()
                data = conn.recv(1024)
                if data:
                    response = f"Backend response: {data.decode()}"
                    conn.send(response.encode())
                conn.close()
        except KeyboardInterrupt:
            pass
        finally:
            sock.close()

    def proxy_server(self):
        # Create proxy server that forwards requests to backend
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.proxy_host, self.proxy_port))
        sock.listen(1)
        print(f"Proxy server at {self.proxy_host}:{self.proxy_port}")
        
        try:
            while True:
                client, addr = sock.accept()
                backend_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                backend_sock.connect((self.proxy_host, self.backend_port))
                
                data = client.recv(1024)
                if data:
                    backend_sock.send(data)
                    response = backend_sock.recv(1024)
                    client.send(response)
                
                backend_sock.close()
                client.close()
        except KeyboardInterrupt:
            pass
        finally:
            sock.close()

    def proxy_client(self):
        # Connect to proxy server and send message
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.proxy_host, self.proxy_port))
        
        message = input("Message: ").strip() or "Hello through proxy"
        sock.send(message.encode())
        
        response = sock.recv(1024)
        print(f"Response: {response.decode()}")
        sock.close()

    def run_demo(self):
        # Run complete proxy demo with all components
        print("Running proxy demo...")
        
        backend_thread = threading.Thread(target=self.backend_server, daemon=True)
        backend_thread.start()
        time.sleep(1)
        
        proxy_thread = threading.Thread(target=self.proxy_server, daemon=True)
        proxy_thread.start()
        time.sleep(1)
        
        self.proxy_client()

    def run(self):
        # Main menu for proxy server operations
        print("1. Backend 2. Proxy 3. Client 4. Demo")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.backend_server()
        elif choice == '2':
            self.proxy_server()
        elif choice == '3':
            self.proxy_client()
        elif choice == '4':
            self.run_demo()
        