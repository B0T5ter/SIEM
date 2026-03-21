import socket

HOST = '0.0.0.0'  # nasłuchuj na wszystkich interfejsach
PORT = 12345
print("Start")
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Czekam na połączenie...")

conn, addr = server.accept()
print(f"Połączono z {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("Odebrano:", data.decode())
    # wysyłanie odpowiedzi (opcjonalnie)
    reply = input("Twoja wiadomość: ")
    conn.send(reply.encode())

conn.close()