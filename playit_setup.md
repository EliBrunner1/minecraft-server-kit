# Playit.gg Setup — Let Friends Join Without Port Forwarding

Playit.gg is a free tunnel service. It creates a public address that routes
traffic to your local server. No router changes, no static IP needed.

---

## Quick Start

### 1. Download Playit

Go to https://playit.gg/download and download the version for your OS.

| OS      | What to download           |
|---------|----------------------------|
| Windows | `playit-windows-x86_64.exe` |
| macOS   | `playit-darwin-x86_64`      |
| Linux   | `playit-linux-x86_64`       |

### 2. Run Playit for the first time

**Windows:** Double-click the `.exe` file.  
**macOS / Linux:** Open a terminal and run:
```
chmod +x playit-darwin-x86_64
./playit-darwin-x86_64
```

Playit will print a URL in the terminal. Open it in your browser to claim
your free tunnel address (optional — it works without an account too).

### 3. Add a Minecraft tunnel

In the Playit web dashboard (or follow the terminal prompts):

1. Click **Add Tunnel**
2. Select **Minecraft Java**
3. Set **Local Port** to match your server port (default: `25565`)
4. Save. Playit will give you an address like:  
   `abc123.mc.ply.gg`  or  `something.joinmc.link`

### 4. Start order

Always start in this order:

1. Start your Minecraft server (`server\start.bat` or `server/start.sh`)
2. Start Playit (`playit.exe` or `./playit-...`)

### 5. Share the address

Give your friends the Playit address (e.g. `abc123.mc.ply.gg`).  
They add it in Minecraft → Multiplayer → Add Server.  
No port number needed if Playit assigns the default Minecraft port.

---

## Keeping Playit Running

Playit must stay open while friends are playing. If you close it, the tunnel
goes down and friends will disconnect.

**Windows tip:** You can minimise the Playit window to the system tray.

---

## Persistent Address (Free Account)

Without an account, Playit may give you a different address each time.  
Create a free account at https://playit.gg to get a stable, permanent address.

---

## Privacy Notes

- Playit **does not** expose your home IP to players. They connect to Playit's
  servers, which forward traffic to you.
- Do **not** commit `playit.toml` to git — it may contain your tunnel token.
  It is already in `.gitignore`.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Playit says "No agent connected" | Make sure Playit desktop/CLI is running on your PC |
| Friends can't connect | Start the Minecraft server **before** Playit |
| Address keeps changing | Create a free Playit account for a fixed address |
| Wrong port | Check that the tunnel Local Port matches your `config/server-config.json` port |

See `troubleshooting.md` for more.
