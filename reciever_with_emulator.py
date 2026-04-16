import socket
from packet import parse_message, create_ack
from emulator import NetworkEmulator

HOST = "127.0.0.1"
PORT = 5001

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
sock.settimeout(1)

emulator = NetworkEmulator(loss_rate=0.3, delay=0.2)

print("Receiver started...\n")

try:
    while True:
        try:
            data, addr = sock.recvfrom(4096)
        except socket.timeout:
            continue

        msg = parse_message(data)

        if "seq" in msg:
            seq = msg["seq"]
            payload = msg["data"]

            print(f"[RECV] seq={seq} '{payload}'")

            ack = create_ack(seq)
            emulator.transmit(ack, sock, addr)

except KeyboardInterrupt:
    print("\nReceiver stopped")
    sock.close()