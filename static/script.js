document.addEventListener('DOMContentLoaded', () => {
    const tableBody = document.getElementById('packet-body');
    const filterSelect = document.getElementById('protocol-filter');
    
    // Stats elements
    const totalEl = document.getElementById('total-packets');
    const tcpEl = document.getElementById('tcp-packets');
    const udpEl = document.getElementById('udp-packets');
    const ipsEl = document.getElementById('unique-ips');
    
    let allPackets = [];
    let displayedPacketsCount = 0;
    
    const uniqueIPs = new Set();
    let stats = {
        total: 0,
        tcp: 0,
        udp: 0
    };

    function updateStats() {
        // Simple easing animation for numbers could be added here
        totalEl.textContent = stats.total;
        tcpEl.textContent = stats.tcp;
        udpEl.textContent = stats.udp;
        ipsEl.textContent = uniqueIPs.size;
    }

    function getProtocolBadge(protocol) {
        let className = 'badge-other';
        if (protocol === 'TCP') className = 'badge-tcp';
        else if (protocol === 'UDP') className = 'badge-udp';
        else if (protocol === 'ICMP') className = 'badge-icmp';
        
        return `<span class="badge ${className}">${protocol}</span>`;
    }

    function createRow(packet) {
        const tr = document.createElement('tr');
        tr.className = 'new-row';
        
        const time = packet.timestamp || new Date().toLocaleTimeString();
        const srcIp = packet.src_ip || 'N/A';
        const dstIp = packet.dst_ip || 'N/A';
        const srcPort = packet.sport !== undefined ? packet.sport : '-';
        const dstPort = packet.dport !== undefined ? packet.dport : '-';
        const proto = packet.protocol || 'Unknown';
        
        // Form details string
        const details = `${srcIp}:${srcPort} ➔ ${dstIp}:${dstPort}`;
        
        tr.innerHTML = `
            <td>${time}</td>
            <td>${getProtocolBadge(proto)}</td>
            <td style="color: #a0a0d0">${srcIp}</td>
            <td>${srcPort}</td>
            <td style="color: #a0a0d0">${dstIp}</td>
            <td>${dstPort}</td>
            <td style="opacity: 0.6; font-size: 0.8rem">${details}</td>
        `;
        return tr;
    }

    function updateTable() {
        const filterStr = filterSelect.value;
        const packetsToRender = allPackets.filter(p => filterStr === 'ALL' || p.protocol === filterStr);
        
        // Instead of replacing entire innerHTML, we will prepend new rows up to a limit
        // To keep it simple, we just re-render the last 200 packets matching the filter for performance
        const renderList = packetsToRender.slice(-100).reverse();
        
        tableBody.innerHTML = '';
        renderList.forEach(p => {
            tableBody.appendChild(createRow(p));
        });
    }

    function processNewPackets(data) {
        if (!data || data.length === 0) return;
        
        // Efficient way: we just replace allPackets with the new list if it's from server (since server holds max 1000)
        // Recalculate stats entirely or incrementally (simplest is entirely based on the 1000 list)
        allPackets = data;
        
        // Process stats
        stats.total = 0;
        stats.tcp = 0;
        stats.udp = 0;
        uniqueIPs.clear();
        
        data.forEach(p => {
            stats.total++;
            if (p.protocol === 'TCP') stats.tcp++;
            if (p.protocol === 'UDP') stats.udp++;
            
            if (p.src_ip !== 'N/A') uniqueIPs.add(p.src_ip);
            if (p.dst_ip !== 'N/A') uniqueIPs.add(p.dst_ip);
        });
        
        updateStats();
        updateTable();
    }

    function fetchPackets() {
        fetch('/api/packets')
            .then(res => res.json())
            .then(data => {
                processNewPackets(data);
            })
            .catch(err => console.error("Error fetching packets:", err));
    }

    // Update on filter change
    filterSelect.addEventListener('change', updateTable);

    // Initial fetch
    fetchPackets();

    // Poll every 1.5 seconds
    setInterval(fetchPackets, 1500);
});
