import socket

s = socket.socket()

print("Socket created")

s.bind(('0.0.0.0', 7070))

s.listen(3)

print("Waiting for connections")
k=1
while True:
    
    c, addr = s.accept()
    print("Connected with", addr)
    
    while True:

        msg = c.recv(1024).decode()

        if msg.lower() == "exit":
            print("Client disconnected")
            break

        print(f"Client {k}:", msg)

        val = input("You: ")

        c.send(val.encode())

        if val.lower() == "exit":
            break
    c.close()
    val = input("wanna stop server: ")
    if val.lower() == "yes":
        break
    k+=1
s.close()