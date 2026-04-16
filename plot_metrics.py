# plot_metrics.py (FINAL BULLETPROOF VERSION)

import matplotlib.pyplot as plt
import os

def safe_mkdir(path):
    if os.path.exists(path):
        if not os.path.isdir(path):
            os.remove(path)
            os.mkdir(path)
    else:
        os.mkdir(path)

def ensure_graph_folder():
    safe_mkdir("results")
    safe_mkdir("results/graphs")

def plot_metrics(metrics_data):
    ensure_graph_folder()

    labels = list(metrics_data.keys())
    values = list(metrics_data.values())

    plt.figure(figsize=(8,5))
    plt.barh(labels, values)
    plt.title("Protocol Performance Metrics")

    plt.tight_layout()
    plt.savefig("results/graphs/metrics.png")
    plt.show()


def plot_rtt(rtt_list):
    ensure_graph_folder()

    plt.figure(figsize=(8,5))
    plt.plot(rtt_list, marker='o')
    plt.title("RTT over Time")

    plt.grid(True)
    plt.savefig("results/graphs/rtt.png")
    plt.show()


def plot_throughput(throughput_list):
    ensure_graph_folder()

    plt.figure(figsize=(8,5))
    plt.plot(throughput_list)
    plt.title("Throughput over Time")

    plt.grid(True)
    plt.savefig("results/graphs/throughput.png")
    plt.show()