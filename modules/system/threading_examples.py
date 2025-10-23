import socket
import threading
import socketserver
import time

class ThreadingExamples:
    def __init__(self):
        # Threading examples configuration
        self.host = 'localhost'
        self.port = 0

    def threading_server_example(self):
        # Example of threaded server with multiple clients
        def client(ip, port, message):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((ip, port))
            try:
                sock.sendall(message.encode('utf-8'))
                response = sock.recv(1024)
                print(f"Client received: {response.decode('utf-8')}")
            finally:
                sock.close()
        
        class ThreadedTCPRequestHandler(socketserver.BaseRequestHandler):
            def handle(self):
                data = self.request.recv(1024).decode('utf-8')
                current_thread = threading.current_thread()
                response = f"{current_thread.name}: {data}"
                self.request.sendall(response.encode('utf-8'))
        
        class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
            pass
        
        server = ThreadedTCPServer((self.host, self.port), ThreadedTCPRequestHandler)
        ip, port = server.server_address
        server_thread = threading.Thread(target=server.serve_forever, daemon=True)
        server_thread.start()
        print(f"Server running: {ip}:{port}")
        
        clients = []
        for i in range(3):
            client_thread = threading.Thread(
                target=client, 
                args=(ip, port, f"Hello client {i+1}")
            )
            clients.append(client_thread)
            client_thread.start()
        
        for client_thread in clients:
            client_thread.join()
        
        server.shutdown()
        print("Threading example completed")

    def simple_threading_example(self):
        # Demonstrate basic threading with worker functions
        def worker(name, delay):
            for i in range(3):
                print(f"Worker {name}: {i+1}")
                time.sleep(delay)
        
        threads = []
        for i in range(3):
            thread = threading.Thread(target=worker, args=(f"Thread-{i+1}", 0.5))
            threads.append(thread)
            thread.start()
        
        for thread in threads:
            thread.join()
        
        print("Simple threading example completed")

    def run(self):
        # Main menu for threading examples
        print("1. Threading Server 2. Simple Threading 3. Both")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.threading_server_example()
        elif choice == '2':
            self.simple_threading_example()
        elif choice == '3':
            self.simple_threading_example()
            print()
            self.threading_server_example()
        