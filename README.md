# Expose Localhost Scripts

A collection of "Smart Scripts" to expose your localhost (Flask, Node, NextJS, etc.) to the internet safely using Cloudflare Tunnels.

## Requirements

1. **Cloudflared Installed:**
   - Windows: `winget install --id Cloudflare.cloudflared`
   - Mac: `brew install cloudflared`
2. **Python:** Installed and added to your PATH.

---

## 1. Quick Tunnel (`quick_tunnel.py`)
Use this for **temporary testing**. No account or domain is needed.

**Setup:**
1. Open `quick_tunnel.py` in a text editor.
2. Change `LOCAL_PORT` to match your app (e.g., `5000`).

**Usage:**
```bash
python quick_tunnel.py
```
*It will generate a random URL (e.g., https://jellyfish-random.trycloudflare.com).*

---

## 2. Custom Domain Tunnel (`custom_domain.py`)
Use this for a **permanent** link using your own domain (e.g., `app.yourdomain.com`).

**Setup:**
1. Open `custom_domain.py` in a text editor.
2. Edit the **USER CONFIGURATION** section:
   ```python
   TUNNEL_NAME = "my-app-tunnel"        # Any name you want
   PUBLIC_HOSTNAME = "app.mysite.com"   # Your domain or subdomain
   LOCAL_PORT = 5000                    # Your local app port
   ```

**Usage:**
```bash
python custom_domain.py
```

**What it does automatically:**
1. Checks if you are logged in to Cloudflare (prompts login if not).
2. Cleans up any broken tunnels with the same name.
3. Creates a new tunnel and authenticates it.
4. Routes your domain DNS to this tunnel automatically.
5. Generates the necessary config files.
6. Starts the tunnel.

**Note:** The domain must already be active in your Cloudflare account.
