import socket
import threading
from queue import Queue
import argparse

# ==========================================
# Multi-Threaded Port Scanner & Banner Grabber
# Author: Susan Maina
# ==========================================

# Queue to hold ports to scan
port_queue = Queue()

# List to store open ports
open_ports = []

# Lock for thread-safe printing
print_lock = threading.Lock()


def grab_banner(target, port):
    """
    Attempts to grab a banner from an open service.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)

        sock.connect((target, port))

        try:
            banner = sock.recv(1024).decode(errors="ignore").strip()

            if banner:
                return banner
        except:
            pass

        return "No banner available"

    except:
        return "Banner unavailable"

    finally:
        sock.close()


def scan_port(target):
    """
    Worker thread that scans ports.
    """
    while not port_queue.empty():

        port = port_queue.get()

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)

            result = sock.connect_ex((target, port))

            if result == 0:

                banner = grab_banner(target, port)

                with print_lock:
                    print(f"[OPEN] Port {port}")
                    print(f"       Banner: {banner}\n")

                open_ports.append((port, banner))

            sock.close()

        except:
            pass

        finally:
            port_queue.task_done()


def main():

    parser = argparse.ArgumentParser(
        description="Multi-threaded Port Scanner"
    )

    parser.add_argument(
        "target",
        help="Target IP address or hostname"
    )

    parser.add_argument(
        "-s",
        "--start",
        type=int,
        default=1,
        help="Starting port (default = 1)"
    )

    parser.add_argument(
        "-e",
        "--end",
        type=int,
        default=1024,
        help="Ending port (default = 1024)"
    )

    parser.add_argument(
        "-t",
        "--threads",
        type=int,
        default=100,
        help="Number of threads (default = 100)"
    )

    args = parser.parse_args()

    target = socket.gethostbyname(args.target)

    print("=" * 55)
    print("      Python Multi-threaded Port Scanner")
    print("=" * 55)
    print(f"Target      : {args.target}")
    print(f"IP Address  : {target}")
    print(f"Port Range  : {args.start}-{args.end}")
    print(f"Threads     : {args.threads}")
    print("=" * 55)

    # Populate queue
    for port in range(args.start, args.end + 1):
        port_queue.put(port)

    # Start threads
    for _ in range(args.threads):
        thread = threading.Thread(target=scan_port, args=(target,))
        thread.daemon = True
        thread.start()

    port_queue.join()

    print("\n" + "=" * 55)

    if open_ports:

        print("Scan Complete")
        print("=" * 55)

        for port, banner in sorted(open_ports):
            print(f"Port {port:<5} OPEN")
            print(f"Banner : {banner}\n")

    else:
        print("No open ports found.")

    print("=" * 55)


if __name__ == "__main__":
    main()