import socket

Host = '126.0.0.0'
Port = '8000'

with socket.socket(socket.AF_INET , socket.SOCK_STREAM) as s:
    s.bind((Host, Port))
    # listening the max 5 connection 
    s.listen(5)
    print(f"the connection has been estalished {Host} , {Port}")

    client_conn , client_add = s.accept()
    print(f"the client connection {client_conn}")

    with client_conn:
        print(f"the address = {client_add}")
        while True:
            data = s.recv(1024)
            if not data:
                # client_conn.close()
                # s.close()
                break
            client_conn.sendall(data)



