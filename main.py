from sniffer import start_sniffing
from analyzer import analyze_packet
from filter import apply_filter
from logger import log_packet
import sys

def process_packet(packet):
    data = analyze_packet(packet)
    
    # We apply no filter by default, this can be customized based on requirements
    if apply_filter(data):
        print("\nPacket Captured:")
        print(data)
        log_packet(data)

if __name__ == "__main__":
    print("Starting Packet Sniffer...")
    try:
        start_sniffing(process_packet)
    except PermissionError:
        print("Error: Starting the sniffer requires administrator privileges.")
        print("Please run this terminal as an Administrator.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
