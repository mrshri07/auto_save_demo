import socket

# created new socket called s
s = socket.socket(socket.AF_INET , socket.SOCK_STREAM)

# bind the Host and port
Host = '196.267.0.0'
Port = '5000'

s.bind((Host , Port))

# now its ready to listen 
s.listen(5)

# accept the connection from client
conn, addres = s.accept()
print(f"it is the address of the {conn}")

#recieving the data
data = conn.recv(1024)
print(f"this is gona decode the data {data.decode()}")

# sending the data 
conn.sendall(b"mesage sending")

# closing up all the connection
conn.close()
s.close()


