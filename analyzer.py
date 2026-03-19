from scapy.all import IP, TCP, UDP, ICMP
from datetime import datetime

def analyze_packet(packet):
    data = {}
    
    # Optional: add a timestamp
    data['timestamp'] = datetime.now().strftime("%H:%M:%S")

    if packet.haslayer(IP):
        ip_layer = packet[IP]
        data['src_ip'] = ip_layer.src
        data['dst_ip'] = ip_layer.dst
    else:
        data['src_ip'] = 'N/A'
        data['dst_ip'] = 'N/A'

    if packet.haslayer(TCP):
        data['protocol'] = 'TCP'
        data['sport'] = packet[TCP].sport
        data['dport'] = packet[TCP].dport

    elif packet.haslayer(UDP):
        data['protocol'] = 'UDP'
        data['sport'] = packet[UDP].sport
        data['dport'] = packet[UDP].dport
        
    elif packet.haslayer(ICMP):
        data['protocol'] = 'ICMP'
        data['sport'] = 'N/A'
        data['dport'] = 'N/A'

    else:
        data['protocol'] = 'Other'
        data['sport'] = 'N/A'
        data['dport'] = 'N/A'

    return data
