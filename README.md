# Expose Localhost Scripts

A collection of "Smart Scripts" to expose your localhost (Flask, Node, NextJS, etc.) to the internet safely using Cloudflare.

## Requirements

1. **Cloudflared Installed:**
   - Windows: `winget install --id Cloudflare.cloudflared`
   - Mac: `brew install cloudflared`
2. **Python:** Installed and added to your PATH.

---

## 1. Quick Tunnel (`quick_tunnel.py`)
Use this for **temporary testing**. No account or domain is needed.

**Setup:**
1. Open `quick_tunnel.py`.
2. Change `LOCAL_PORT` to match your app (e.g., `5000`).

**Usage:**
```bash
python quick_tunnel.py
```
*It will generate a random URL (e.g., https://jellyfish-random.trycloudflare.com).*

---

## 2. Custom Domain Tunnel (`custom_domain.py`)
Use this for a **permanent** link using your own domain.

**Setup:**
1. Open `custom_domain.py`.
2. Edit the **USER CONFIGURATION** section:
   ```python
   PUBLIC_HOSTNAME = "app.mysite.com"   # Your domain or subdomain
   LOCAL_PORT = 5000                    # Your local app port
   ```

**Usage:**
```bash
python custom_domain.py
```

**How it works:**
The script automatically names the tunnel based on your domain (e.g., `app.mysite.com` -> `app-mysite-com`), logs you in if needed, handles DNS routing, and starts the secure connection.

