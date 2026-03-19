import tkinter as tk
from tkinter import ttk
import threading
from sniffer import start_sniffing
from analyzer import analyze_packet
from filter import apply_filter
import sys

# Global flag to control sniffing thread
sniffing_active = False

def process_gui_packet(packet, tree):
    if not sniffing_active:
        return
        
    data = analyze_packet(packet)
    
    # Optional filtering can be added here
    if apply_filter(data):
        src = data.get('src_ip', 'Unknown')
        dst = data.get('dst_ip', 'Unknown')
        proto = data.get('protocol', 'Unknown')
        sport = data.get('sport', 'N/A')
        dport = data.get('dport', 'N/A')
        
        # Insert at the top of the treeview
        tree.insert('', 0, values=(src, dst, proto, sport, dport))

def run_sniffer(tree):
    try:
        start_sniffing(lambda pkt: process_gui_packet(pkt, tree))
    except Exception as e:
        print(f"Error starting sniffer: {e}")

def toggle_sniffing(btn, tree):
    global sniffing_active
    if not sniffing_active:
        sniffing_active = True
        btn.config(text="Stop Sniffing", bg="red", fg="white")
        # Start sniffer in a daemon thread so it doesn't block GUI
        t = threading.Thread(target=run_sniffer, args=(tree,), daemon=True)
        t.start()
    else:
        sniffing_active = False
        btn.config(text="Start Sniffing", bg="green", fg="white")

def setup_gui():
    root = tk.Tk()
    root.title("Python Network Packet Sniffer")
    root.geometry("800x600")

    # Top Controls
    top_frame = tk.Frame(root, pady=10)
    top_frame.pack(fill=tk.X)

    title_label = tk.Label(top_frame, text="Live Network Traffic", font=("Arial", 16, "bold"))
    title_label.pack(side=tk.LEFT, padx=20)

    # Treeview (Table format)
    columns = ('Source IP', 'Destination IP', 'Protocol', 'Source Port', 'Dest Port')
    tree = ttk.Treeview(root, columns=columns, show='headings', height=20)
    
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor=tk.CENTER, width=150)
        
    tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    # Scrollbar for treeview
    scrollbar = ttk.Scrollbar(root, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    start_btn = tk.Button(top_frame, text="Start Sniffing", bg="green", fg="white", 
                          font=("Arial", 12, "bold"), width=15, 
                          command=lambda: toggle_sniffing(start_btn, tree))
    start_btn.pack(side=tk.RIGHT, padx=20)

    root.mainloop()

if __name__ == "__main__":
    setup_gui()
