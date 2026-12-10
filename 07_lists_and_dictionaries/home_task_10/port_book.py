SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port):
    """Return the service name for a given port, or 'unknown' if not found."""
    return SERVICES.get(port, "unknown")

known = []
unknown = []

while True:
    raw = input("Port (or done): ").strip()
    if raw == "done":
        break
    if not raw.isdigit():
        print("Not a number.")
        continue

    port = int(raw)
    service = describe(port)
    print(f"{port}: {service}")

    if service == "unknown":
        unknown.append(port)
    else:
        known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")
