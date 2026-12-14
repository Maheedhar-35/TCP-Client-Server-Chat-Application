import socket

c = socket.socket()

c.connect(('10.167.162.248', 8989))

while True:

    name = input("You: ")

    c.send(name.encode())

    if name.lower() == "exit":
        break

    msg = c.recv(1024).decode()

    print("Server:", msg)

    if msg.lower() == "exit":
        break

c.close()