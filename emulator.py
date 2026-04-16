import random
import time

class NetworkEmulator:
    def __init__(self, loss_rate=0.3, delay=0.2):
        self.loss_rate = loss_rate
        self.delay = delay

    def transmit(self, packet, sock, addr):
        if random.random() < self.loss_rate:
            print("[DROP] Packet lost in network")
            return False

        time.sleep(self.delay)
        sock.sendto(packet, addr)
        return True