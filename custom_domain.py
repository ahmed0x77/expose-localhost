import os
import subprocess
import sys
import re
from pathlib import Path

# ==========================================
#  USER CONFIGURATION
# ==========================================
# 1. The full domain you want to use (e.g., app.yourdomain.com)
PUBLIC_HOSTNAME = "sub.yourdomain.com"

# 2. The local port your app is running on
LOCAL_PORT = 5000
# ==========================================

# AUTOMATICALLY DERIVED CONFIGURATION
# We replace dots with dashes to create a valid tunnel name (e.g., auth-rafeuddaraj-me)
TUNNEL_NAME = re.sub(r'[^a-zA-Z0-9-]', '-', PUBLIC_HOSTNAME)

def log(msg):
    print(f"[*] {msg}")

def error_exit(msg):
    print(f"[-] ERROR: {msg}")
    input("Press Enter to exit...")
    sys.exit(1)

def get_cloudflared_dir():
    return Path.home() / ".cloudflared"

def run_command(command, ignore_fail=False):
    print(f"\n> Running: {command}")
    try:
        process = subprocess.Popen(
            command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
        stdout, stderr = process.communicate()
        
        if stdout: print(f"OUTPUT: {stdout.strip()}")
        if stderr: print(f"STDERR: {stderr.strip()}")
            
        return process.returncode, stdout if stdout else ""
    except Exception as e:
        error_exit(f"System error: {e}")

def check_installation():
    log("Checking installation...")
    code, _ = run_command("cloudflared --version")
    if code != 0:
        error_exit("cloudflared not found. Run: winget install --id Cloudflare.cloudflared")

def ensure_auth():
    cf_dir = get_cloudflared_dir()
    cert_path = cf_dir / "cert.pem"
    
    if not cert_path.exists():
        log("Logging in...")
        run_command("cloudflared tunnel login")
        print(">>> Please authorize in the browser.")
        input(">>> Press ENTER here once you have authorized...")
        if not cert_path.exists(): error_exit("Login failed.")
    else:
        log("Authenticated.")

def create_tunnel():
    log(f"Cleaning up old tunnel '{TUNNEL_NAME}'...")
    run_command(f"cloudflared tunnel delete -f {TUNNEL_NAME}", ignore_fail=True)
    
    log(f"Creating tunnel '{TUNNEL_NAME}'...")
    code, out = run_command(f"cloudflared tunnel create {TUNNEL_NAME}")
    
    if code != 0: error_exit("Failed to create tunnel.")

    match = re.search(r"written to\s+(.*\.json)", out)
    if match:
        creds_path = match.group(1).strip()
        tunnel_id = os.path.basename(creds_path).replace(".json", "")
        log(f"Tunnel Created! ID: {tunnel_id}")
        return tunnel_id, creds_path
    else:
        error_exit("Could not find credentials file in output.")

def setup_config(tunnel_id, creds_file):
    cf_dir = get_cloudflared_dir()
    config_path = cf_dir / f"config_{TUNNEL_NAME}.yml"
    safe_creds_path = creds_file.replace("\\", "\\\\")

    yaml_content = f"""
tunnel: {tunnel_id}
credentials-file: {safe_creds_path}

ingress:
  - hostname: {PUBLIC_HOSTNAME}
    service: http://localhost:{LOCAL_PORT}
  - service: http_status:404
"""
    with open(config_path, "w") as f:
        f.write(yaml_content)
    return config_path

if __name__ == "__main__":
    print("--- CUSTOM DOMAIN TUNNEL ---")
    check_installation()
    ensure_auth()
    
    tid, creds_path = create_tunnel()
    
    log(f"Routing DNS: {PUBLIC_HOSTNAME}...")
    run_command(f"cloudflared tunnel route dns -f {TUNNEL_NAME} {PUBLIC_HOSTNAME}")
    
    conf_path = setup_config(tid, creds_path)
    
    print("\n" + "="*40)
    print(f"   STARTING: https://{PUBLIC_HOSTNAME}")
    print("="*40 + "\n")
    
    cmd = f'cloudflared tunnel --config "{conf_path}" run {TUNNEL_NAME}'
    try:
        subprocess.run(cmd, shell=True)
    except KeyboardInterrupt:
        print("\n[*] Stopped.")