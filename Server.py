import socket
import threading


class komunikator:
    def __init__(self, port):
        self.port = port
        self.socket = socket.socket()
        self.socket.bind(('', port))
        self.socket.listen(5)
        self.clients = {}
        print(f"[Server listening on port {self.port}]")
        self.accept_thread = threading.Thread(target=self.accept_clients)
        self.accept_thread.start()

    def accept_clients(self):
        while True:
            client_socket, addr = self.socket.accept()
            username = client_socket.recv(1024).decode()
            print(f"Got connection from {addr} as '{username}'")
            self.clients[client_socket] = username
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

    def handle_client(self, client_socket):
        client_socket.send("You are connected.".encode())
        while True:
            try:
                msg = client_socket.recv(1024).decode()
                if not msg:
                    break
                sender = self.clients.get(client_socket, "Unknown")
                print(f"[{sender}]: {msg}")
                self.broadcast(f"{sender}: {msg}", client_socket)
            except:
                break
        client_socket.close()
        del self.clients[client_socket]

    def broadcast(self, message, sender_socket):
        for client in list(self.clients.keys()):
            if client != sender_socket:
                try:
                    client.send(message.encode())
                except:
                    client.close()
                    del self.clients[client]


if __name__ == "__main__":
    com = komunikator(3000)
