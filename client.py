import socket

client = socket.socket()
client.connect(("127.0.0.3", 5000))

while True:
    # send message to server
    msg = input("Client: ")
    client.send(msg.encode())

    if msg.lower() == "exit":
        break

    # receive reply from server
    server_msg = client.recv(1024).decode()
    print("Server:", server_msg)

    if server_msg.lower() == "exit":
        break

client.close()
