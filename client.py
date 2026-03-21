import socket

HOST = '10.1.1.100'  # IP serwera
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    msg = input("Wiadomość: ")
    client.send(msg.encode())
    # odbieranie odpowiedzi
    data = client.recv(1024)
    print("Serwer:", data.decode())