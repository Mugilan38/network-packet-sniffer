import threading
from flask import Flask, render_template, jsonify
from sniffer import start_sniffing
from analyzer import analyze_packet
from filter import apply_filter
from logger import log_packet, get_recent_packets

app = Flask(__name__)

# Start the sniffer in a background thread
def sniffer_thread():
    def process_packet(packet):
        try:
            data = analyze_packet(packet)
            if apply_filter(data):
                log_packet(data)
        except Exception as e:
            pass # ignore malformed packets quietly
            
    print("Starting background sniffer Thread...")
    try:
        start_sniffing(process_packet)
    except Exception as e:
        print(f"Failed to start sniffer: {e}")

# Start taking network traffic
t = threading.Thread(target=sniffer_thread, daemon=True)
t.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/packets')
def api_packets():
    packets = get_recent_packets()
    return jsonify(packets)

if __name__ == '__main__':
    print("Starting Web Dashboard on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=False)
