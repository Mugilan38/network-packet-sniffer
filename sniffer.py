from scapy.all import sniff

def start_sniffing(callback):
    # Depending on network traffic, you may want to capture specific interface
    # On Windows, you might need to install Npcap first
    sniff(prn=callback, store=False)
