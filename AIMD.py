# AIMD.py (FINAL ULTIMATE VERSION)

import socket
import time
import os
from packet import create_packet, parse_message
from metrics import Metrics
from plot_metrics import plot_metrics, plot_rtt, plot_throughput

HOST = "127.0.0.1"
PORT = 5001
TIMEOUT = 1.5

messages = input("Enter message: ").split()

# 🔥 SAFE FOLDER CREATION
def safe_mkdir(path):
    if os.path.exists(path):
        if not os.path.isdir(path):
            os.remove(path)
            os.mkdir(path)
    else:
        os.mkdir(path)

safe_mkdir("results")
safe_mkdir("results/logs")

# 🔥 FIXED UTF-8 LOG FILE (IMPORTANT)
log_filename = f"results/logs/run_{int(time.time())}.txt"
log_file = open(log_filename, "w", encoding="utf-8")

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(0.5)

base = 0
next_seq = 0
window = 1

timers = {}
metrics = Metrics()
throughput_list = []

print("\n🚀 Adaptive Sender Started...\n")

def log(msg):
    print(msg)
    log_file.write(msg + "\n")

try:
    while base < len(messages):

        # 📤 SEND
        while next_seq < base + window and next_seq < len(messages):
            pkt = create_packet(next_seq, messages[next_seq])
            sock.sendto(pkt, (HOST, PORT))

            log(f"[SEND] seq={next_seq} window={window}")

            metrics.record_send(len(pkt))
            timers[next_seq] = time.time()
            next_seq += 1

        # 📥 RECEIVE ACK
        try:
            data, _ = sock.recvfrom(4096)
            ack = parse_message(data)["ack"]

            log(f"[ACK ] seq={ack}")

            metrics.record_ack(len(pkt))

            if ack in timers:
                rtt = time.time() - timers[ack]
                metrics.record_rtt(rtt)

            base = ack + 1
            window += 1
            log(f"[AIMD UP] window={window}")   # 🔥 replaced arrow

        except socket.timeout:
            pass

        # 🔁 TIMEOUT
        for seq in range(base, next_seq):
            if time.time() - timers.get(seq, 0) > TIMEOUT:
                log(f"[TIMEOUT] seq={seq} → retransmitting")

                pkt = create_packet(seq, messages[seq])
                sock.sendto(pkt, (HOST, PORT))

                metrics.record_retransmission(len(pkt))

                window = max(1, window // 2)
                log(f"[AIMD DOWN] window={window}")  # 🔥 replaced arrow

                timers[seq] = time.time()

        # 📊 Throughput
        elapsed = time.time() - metrics.start_time
        throughput = metrics.total_bytes_sent / elapsed if elapsed > 0 else 0
        throughput_list.append(throughput)

except KeyboardInterrupt:
    log("\n🛑 Stopped by user")

finally:
    results = metrics.get_results()

    log("\n===== PERFORMANCE METRICS =====")
    for k, v in results.items():
        log(f"{k}: {v}")

    # 📈 Graphs
    plot_metrics(results)
    plot_rtt(metrics.rtt_list)
    plot_throughput(throughput_list)

    log_file.close()
    sock.close()