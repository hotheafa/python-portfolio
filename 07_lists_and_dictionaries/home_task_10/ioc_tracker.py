# Track indicators of compromise (IOCs) in a login log.
ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of FAILED event tuples from LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed


def count_by_ip(events):
    """Return a dictionary mapping each IP in events to its event count."""
    counts = {}
    for _, _, _, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    """Return a set of all unique usernames present in events."""
    users = set()
    for _, _, user, _ in events:
        users.add(user)
    return users


def group_by_user(events):
    """Return a dictionary mapping each user to a list of IPs from events."""
    by_user = {}
    for _, _, user, ip in events:
        if user not in by_user:
            by_user[user] = []
        by_user[user].append(ip)
    return by_user


def top_ip(counts):
    """Return a tuple (ip, count) with the largest count in sorted order."""
    best_ip = ""
    most = -1
    for ip in sorted(counts):
        if counts[ip] > most:
            best_ip = ip
            most = counts[ip]
    return (best_ip, most)


def show_summary():
    """Print overall event totals, unique IPs, and users with failures."""
    failed = failed_events()
    all_ips = set()
    for _, _, _, ip in LOG:
        all_ips.add(ip)

    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print(f"Users with failures: {', '.join(failed_users)}")


def show_counts():
    """Print failed attempt counts per IP with ALERT flag and top IP."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        flag = " ALERT" if counts[ip] >= ALERT_LIMIT else ""
        print(f"{ip}: {counts[ip]}{flag}")

    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")


def show_user(user):
    """Print failure count and unique sorted IPs for a given user."""
    clean_user = user.strip().lower()
    failed = failed_events()
    by_user = group_by_user(failed)

    if clean_user not in by_user:
        print(f"No failures for {clean_user}.")
        return

    ips = by_user[clean_user]
    unique_ips = sorted(set(ips))
    print(f"{clean_user}: {len(ips)} failures from {', '.join(unique_ips)}")


def show_blocked():
    """Print sorted block-listed IPs that appeared anywhere in LOG."""
    seen_ips = set()
    for _, _, _, ip in LOG:
        seen_ips.add(ip)

    matched = sorted(seen_ips & BLOCKLIST)
    print(f"Block-listed IPs seen: {', '.join(matched)}")


def watch(ip):
    """Add an IP to the watchlist if not already present, and print status."""
    clean_ip = ip.strip()
    if clean_ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(clean_ip)
        all_counts = count_by_ip(LOG)
        total = all_counts.get(clean_ip, 0)
        print(f"Watching {clean_ip}: {total} events")

    print(f"Watchlist: {', '.join(sorted(watchlist))}")


def show_menu():
    """Display the interactive IOC Tracker menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ")
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ")
        watch(ip)
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")
