import requests
import threading
import time
import psutil

CAMOFOX_URL = "http://localhost:9377"
CHANNEL = "joojfps"


def start_bot(user_id, channel, tab_ids, lock):
    print(f"[INFO] Starting bot: {user_id}")
    # Open a tab to the Twitch channel
    payload = {
        "userId": user_id,
        "sessionKey": f"{user_id}_session",
        "url": f"https://www.twitch.tv/{channel}"
    }
    try:
        resp = requests.post(f"{CAMOFOX_URL}/tabs", json=payload)
        if resp.status_code == 200:
            tab_id = resp.json().get("tabId")
            print(f"[SUCCESS] {user_id}: Tab opened (tabId={tab_id})")
            with lock:
                tab_ids[user_id] = tab_id
        else:
            print(f"[ERROR] {user_id}: Failed to open tab ({resp.status_code}) {resp.text}")
    except Exception as e:
        print(f"[ERROR] {user_id}: Exception {e}")


def main():
    print("Type START to run bots...")
    while True:
        cmd = input().strip().upper()
        if cmd == "START":
            try:
                bot_count = int(input("How many bots to launch? ").strip())
                if bot_count < 1:
                    print("[WARN] Please enter a positive integer.")
                    continue
            except ValueError:
                print("[WARN] Invalid number. Please enter a positive integer.")
                continue
            print(f"[INFO] Launching {bot_count} bots...")
            threads = []
            tab_ids = {}
            lock = threading.Lock()
            for i in range(bot_count):
                user_id = f"bot{i+1}"
                t = threading.Thread(target=start_bot, args=(user_id, CHANNEL, tab_ids, lock))
                t.start()
                threads.append(t)

            # Start resource monitoring thread
            monitor_thread = threading.Thread(target=monitor_resources, args=(tab_ids, lock,))
            monitor_thread.daemon = True
            monitor_thread.start()

            for t in threads:
                t.join()
            print("[INFO] All bots launched.")
            print("[INFO] Monitoring resource usage. Press Ctrl+C to stop.")
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n[INFO] Stopped monitoring.")
        else:
            print("Type START to run bots...")

def monitor_resources(tab_ids, lock):
    # Find camofox-browser processes
    while True:
        time.sleep(30)
        procs = [p for p in psutil.process_iter(['pid', 'name', 'memory_info', 'cmdline']) if 'camofox' in ' '.join(p.info.get('cmdline', [])) or 'camofox' in (p.info.get('name') or '').lower()]
        total_mem = 0
        print("\n[RESOURCE USAGE] camofox-browser processes:")
        for p in procs:
            mem_mb = p.info['memory_info'].rss / 1024 / 1024
            total_mem += mem_mb
            print(f"  PID {p.info['pid']}: {mem_mb:.2f} MB")
        print(f"[RESOURCE USAGE] Total camofox-browser memory: {total_mem:.2f} MB\n")

if __name__ == "__main__":
    main()
