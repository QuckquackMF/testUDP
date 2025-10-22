import socket
import random
import time

HOST = '0.0.0.0'
PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"[SERVER] In ascolto su {HOST}:{PORT}...")

received_msgs = set()
total_messages = 10
unique_received = 0
duplicate_received = 0

while True:
    data, addr = server_socket.recvfrom(1024)
    message = data.decode()
    print(f"[SERVER] Ricevuto da {addr}: {message}")

    try:
        msg_id = int(message.split('#')[1])
    except (IndexError, ValueError):
        msg_id = None

    if random.random() < 0.3:
        print(f"[SERVER] Messaggio scartato (simulazione perdita).")
        continue

    if msg_id in received_msgs:
        duplicate_received += 1
        print(f"[SERVER] Messaggio duplicato #{msg_id} ricevuto, invio solo ACK.")
    else:
        unique_received += 1
        received_msgs.add(msg_id)
        print(f"[SERVER] Nuovo messaggio #{msg_id} elaborato.")

    delay = random.uniform(0, 5)
    print(f"[SERVER] Ritardo di {delay:.2f} secondi prima di inviare ACK.")
    time.sleep(delay)

    ack_message = f"ACK #{msg_id}"
    server_socket.sendto(ack_message.encode(), addr)

    print(f"[SERVER] Messaggi unici ricevuti: {unique_received}/{total_messages} | Duplicati: {duplicate_received}\n")