# metrics.py (FINAL BEST VERSION)

import time

class Metrics:
    def __init__(self):
        self.start_time = time.time()

        # Byte tracking
        self.total_bytes_sent = 0       # includes retransmissions
        self.total_bytes_acked = 0      # useful data delivered

        # Packet tracking
        self.total_packets_sent = 0     # includes retransmissions
        self.unique_packets_sent = 0    # first-time sends only
        self.ack_packets = 0
        self.retransmissions = 0

        # RTT
        self.rtt_list = []

    # 📦 First-time send
    def record_send(self, size):
        self.total_packets_sent += 1
        self.unique_packets_sent += 1
        self.total_bytes_sent += size

    # 🔁 Retransmission
    def record_retransmission(self, size):
        self.total_packets_sent += 1
        self.retransmissions += 1
        self.total_bytes_sent += size

    # 📥 ACK received
    def record_ack(self, size):
        self.ack_packets += 1
        self.total_bytes_acked += size

    # ⏱ RTT
    def record_rtt(self, rtt):
        self.rtt_list.append(rtt)

    # 📊 Final results
    def get_results(self):
        duration = time.time() - self.start_time

        # 🔹 Throughput = total bytes sent (including retransmissions)
        throughput = self.total_bytes_sent / duration if duration > 0 else 0

        # 🔹 Goodput = useful bytes delivered
        goodput = self.total_bytes_acked / duration if duration > 0 else 0

        # 🔹 Packet Loss (based on retransmissions)
        loss = (self.retransmissions / self.total_packets_sent) * 100 if self.total_packets_sent > 0 else 0

        # 🔹 Efficiency = useful / total
        efficiency = (self.total_bytes_acked / self.total_bytes_sent) * 100 if self.total_bytes_sent > 0 else 0

        # 🔹 RTT
        avg_rtt = sum(self.rtt_list)/len(self.rtt_list) if self.rtt_list else 0

        return {
            "Throughput (bytes/sec)": round(throughput, 2),
            "Goodput (bytes/sec)": round(goodput, 2),
            "Packet Loss (%)": round(loss, 2),
            "Retransmissions": self.retransmissions,
            "Average RTT (ms)": round(avg_rtt * 1000, 2),
            "Efficiency (%)": round(efficiency, 2)
        }