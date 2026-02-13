import subprocess
import sys
import re

# ==========================================
#  USER CONFIGURATION
# ==========================================
# The port your local app is running on
LOCAL_PORT = 5000
# ==========================================

def check_installation():
    try:
        subprocess.run("cloudflared --version", shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        print("[-] Error: cloudflared is not installed or not in PATH.")
        sys.exit(1)

def run_quick_tunnel():
    print(f"\n--- STARTING TEMPORARY QUICK TUNNEL (Port {LOCAL_PORT}) ---")
    print("Requesting a random public URL from Cloudflare...\n")

    cmd = f"cloudflared tunnel --url http://localhost:{LOCAL_PORT}"

    process = subprocess.Popen(
        cmd,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        encoding='utf-8', 
        errors='replace'
    )

    url_found = False

    try:
        while True:
            line = process.stderr.readline()
            if not line and process.poll() is not None:
                break
            
            if line:
                print(line.strip())
                match = re.search(r'(https://[a-zA-Z0-9-]+\.trycloudflare\.com)', line)
                if match and not url_found:
                    public_url = match.group(1)
                    url_found = True
                    print("\n" + "#"*60)
                    print(f"   PUBLIC LINK GENERATED:")
                    print(f"   {public_url}")
                    print("#"*60 + "\n")
                    print("Press Ctrl+C to stop the tunnel.")

    except KeyboardInterrupt:
        print("\n\n[*] Stopping tunnel...")
        process.terminate()
        sys.exit(0)

if __name__ == "__main__":
    check_installation()
    run_quick_tunnel()