import socket
import threading

class SimpleChat:
    def __init__(self):
        # Chat server configuration
        self.host = "localhost"
        self.port = 12346
        self.server_socket = None
        self.is_running = False

    def start_server(self):
        # Create and start chat server
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(1)
        print(f"Server at {self.host}:{self.port}")
        self.is_running = True
        
        try:
            while self.is_running:
                client, addr = self.server_socket.accept()
                thread = threading.Thread(target=self.handle_client, args=(client, addr), daemon=True)
                thread.start()
        except KeyboardInterrupt:
            pass
        finally:
            self.server_socket.close()

    def handle_client(self, client, addr):
        # Handle individual client connections
        try:
            while True:
                msg = client.recv(1024).decode('utf-8')
                if not msg or msg in ['/quit', '/exit']:
                    break
                print(f"Client: {msg}")
                client.send(f"Server: {msg}".encode('utf-8'))
        except:
            pass
        finally:
            client.close()

    def start_client(self):
        # Start chat client and connect to server
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            client.connect((self.host, self.port))
            print("Connected! Type /quit to exit")
            
            recv_thread = threading.Thread(target=self.receive_messages, args=(client,), daemon=True)
            recv_thread.start()
            
            while True:
                msg = input("You: ")
                if msg in ['/quit', '/exit']:
                    break
                client.send(msg.encode('utf-8'))
        except:
            pass
        finally:
            client.close()

    def receive_messages(self, client):
        # Receive messages from server in separate thread
        try:
            while True:
                msg = client.recv(1024).decode('utf-8')
                if not msg:
                    break
                print(f"Server: {msg}")
        except:
            pass

    def run(self):
        # Main menu for chat application
        print("1. Server 2. Client")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.start_server()
        elif choice == '2':
            self.start_client()
        