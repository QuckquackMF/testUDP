import socket

HOST = '127.0.0.1'
PORT = 12345

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(2.5)

MAX_RETRIES = 5

for i in range(1, 11):
    message = f"Ciao dal client! Messaggio #{i}"
    retries = 0
    while retries < MAX_RETRIES:
        print(f"[CLIENT] Invio: {message} (tentativo {retries + 1})")
        client_socket.sendto(message.encode(), (HOST, PORT))

        try:
            data, addr = client_socket.recvfrom(1024)
            ack = data.decode()
            # Controllo che ACK sia per il messaggio corrente
            if ack == f"ACK #{i}":
                print(f"[CLIENT] ACK corretto ricevuto per messaggio #{i}, passo al prossimo.")
                break
            else:
                print(f"[CLIENT] ACK inatteso: {ack}, aspetto ancora.")
        except socket.timeout:
            retries += 1
            print(f"[CLIENT] Timeout: nessun ACK ricevuto, ritento ({retries}/{MAX_RETRIES})")

    else:
        print(f"[CLIENT] Fallito dopo {MAX_RETRIES} tentativi per messaggio #{i}, fermo il client.")
        break

client_socket.close()
print("[CLIENT] Client terminato.")