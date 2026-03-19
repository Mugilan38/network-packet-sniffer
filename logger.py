from collections import deque
import json

# Store the last 1000 packets in memory for the web dashboard
packet_memory = deque(maxlen=1000)

def log_packet(data):
    # Log to file
    with open("packets.log", "a") as f:
        f.write(str(data) + "\n")
    # Log to memory
    packet_memory.append(data)

def get_recent_packets():
    # Return a list copy of the memory
    return list(packet_memory)
