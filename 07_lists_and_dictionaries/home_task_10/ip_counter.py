def count_ips(ips):
    """Return a dictionary mapping each IP address to its count."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def most_frequent(counts):
    """Return a tuple (ip, count) for the most frequent IP in sorted order."""
    top_ip = ""
    most = -1
    for ip in sorted(counts):
        if counts[ip] > most:
            top_ip = ip
            most = counts[ip]
    return (top_ip, most)

line = input("IP addresses: ").strip()
if not line:
    print("No addresses.")
else:
    ips = line.split()
    counts = count_ips(ips)

    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    top_ip, top_count = most_frequent(counts)
    print(f"Most frequent: {top_ip} ({top_count})")
