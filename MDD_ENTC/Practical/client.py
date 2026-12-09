import socket
import time
import sys

SERVER_IP = "192.168.10.155"   # <-- change to your server's IP
PORT = 5000
BUFFER_SIZE = 4096
DATA_SIZE = 10 * 1024 * 1024   # 10 MB


def run_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    print(f"Connecting to server {SERVER_IP}:{PORT} ...")
    try:
        client.connect((SERVER_IP, PORT))
    except (ConnectionRefusedError, socket.timeout) as e:
        print(f"[ERROR] Could not connect: {e}")
        sys.exit(1)

    print("Connected!\n")
    print("Sending 10 MB of data...")

    chunk = b"A" * BUFFER_SIZE
    sent = 0
    start_time = time.time()

    try:
        while sent < DATA_SIZE:
            remaining = DATA_SIZE - sent
            data = chunk[:min(BUFFER_SIZE, remaining)]
            client.sendall(data)   # sendall guarantees all bytes are sent
            sent += len(data)
    except BrokenPipeError:
        print("[ERROR] Server closed the connection unexpectedly.")
        sys.exit(1)

    end_time = time.time()
    client.close()

    elapsed = end_time - start_time
    throughput_mbps = (sent * 8) / elapsed / (1024 * 1024)

    print("\n----- Network Performance -----")
    print(f"Data Sent       : {sent / (1024 * 1024):.2f} MB")
    print(f"Transfer Time   : {round(elapsed, 3)} seconds")
    print(f"Throughput      : {round(throughput_mbps, 2)} Mbps")
    print("-------------------------------")


if __name__ == "__main__":
    run_client()