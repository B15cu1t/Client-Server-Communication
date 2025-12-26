import socket
import threading

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode()
            if not message:
                break
            print( message)
        except:
            print("Connection closed.")
            break

def client_program():
    host = 'localhost'
    port = int(input("Na koja porta sakas da se povrzes?: "))
    name = input("Username?: ")

    client_socket = socket.socket()
    client_socket.connect((host, port))

    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    try:
        client_socket.send(name.encode())
    except:
        pass

    while True:
        message = input()
        if message.lower() == 'exit':
            break
        try:
            client_socket.send(message.encode())
        except:
            print("Failed to send. Connection may be closed.")
            break

    client_socket.close()

if __name__ == "__main__":
    client_program()
