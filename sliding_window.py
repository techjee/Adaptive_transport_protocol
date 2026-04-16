import socket
import time
from packet import create_packet, parse_message

HOST = "127.0.0.1"
PORT = 5001
WINDOW_SIZE = 4
TIMEOUT = 1.5

messages = input("Enter message: ").split()

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(0.5)

base = 0
next_seq = 0
timers = {}

while base < len(messages):

    while next_seq < base + WINDOW_SIZE and next_seq < len(messages):
        packet = create_packet(next_seq, messages[next_seq])
        sock.sendto(packet, (HOST, PORT))
        print(f"[SEND] {next_seq}")
        timers[next_seq] = time.time()
        next_seq += 1

    try:
        data, _ = sock.recvfrom(4096)
        ack = parse_message(data)["ack"]
        print(f"[ACK] {ack}")
        base = ack + 1
    except:
        pass

    for seq in range(base, next_seq):
        if time.time() - timers.get(seq, 0) > TIMEOUT:
            print(f"[RETX] {seq}")
            sock.sendto(create_packet(seq, messages[seq]), (HOST, PORT))
            timers[seq] = time.time()

print("Done")
sock.close()