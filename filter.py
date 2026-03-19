def apply_filter(data, protocol=None, port=None):
    if protocol and data.get('protocol') != protocol:
        return False
        
    if port and data.get('sport') != port and data.get('dport') != port:
        return False
        
    return True
