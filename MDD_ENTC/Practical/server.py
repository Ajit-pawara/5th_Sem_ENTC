import socket
import sys

HOST = "0.0.0.0"      # Listen on all interfaces (fixes binding issues)
PORT = 5000
BUFFER_SIZE = 4096

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server.bind((HOST, PORT))
    except OSError as e:
        print(f"[ERROR] Could not bind to {HOST}:{PORT} -> {e}")
        sys.exit(1)

    server.listen(1)
    print("=" * 45)
    print("        NETWORK PERFORMANCE SERVER")
    print("=" * 45)
    print(f"Server started on {HOST}:{PORT}")
    print("Waiting for client connection...\n")

    conn, address = server.accept()
    print(f"[+] Client connected: {address}")

    total_data = 0
    try:
        while True:
            data = conn.recv(BUFFER_SIZE)
            if not data:
                break
            total_data += len(data)
    except ConnectionResetError:
        print("[!] Client connection reset.")
    finally:
        conn.close()
        server.close()

    print(f"\n[✓] Total data received : {total_data} bytes "
          f"({total_data / (1024 * 1024):.2f} MB)")
    print("[✓] Server stopped.")


if __name__ == "__main__":
    start_server()