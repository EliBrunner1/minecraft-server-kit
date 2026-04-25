# Troubleshooting Guide

Common problems and how to fix them.

---

## Java

### "Java is not installed or not found in PATH"

Java is either missing or the installer did not add it to your PATH.

**Fix:**
1. Download Java 21 from https://adoptium.net/temurin/releases/?version=21
2. Run the installer. On Windows, make sure **"Set JAVA_HOME"** and
   **"Add to PATH"** are checked (they are by default in the Temurin installer).
3. Close **all** open terminal/Command Prompt windows.
4. Open a new one and run: `java -version`
5. Run setup again: `python scripts/setup.py`

### "Java X is installed but Java 21+ is required"

PaperMC 1.21+ requires Java 21. Older versions installed alongside it will not
work.

**Fix:** Install Java 21 (see above). You can keep older versions installed —
just make sure the new Java 21 is first in your PATH, or uninstall the old one.

---

## Starting the Server

### "paper.jar not found"

The server jar was not downloaded yet, or is in the wrong place.

**Fix:** Run `python scripts/setup.py` from the project root. It will download
`server/paper.jar` automatically.

### "EULA not accepted"

Mojang requires you to agree to the Minecraft EULA before running a server.

**Fix:** Run `python scripts/setup.py` — it will ask you to accept the EULA and
write `server/eula.txt`.

### Server crashes immediately with "Address already in use"

Another process is using port 25565 (or whichever port you configured).

**Fix (Windows):**
```
netstat -ano | findstr :25565
```
Find the PID in the last column, then:
```
taskkill /PID <pid> /F
```

**Fix (macOS / Linux):**
```
lsof -i :25565
kill -9 <PID>
```

Or change your server port in `config/server-config.json` and re-run setup.

### "Out of memory" / server crashes with "GC overhead limit exceeded"

Your `ram_max` is set too low, or your PC does not have enough free RAM.

**Fix:** Edit `config/server-config.json` and increase `ram_max` (e.g. `"6G"`).
Re-run `python scripts/setup.py` to regenerate the start scripts.

---

## Connecting to the Server

### You can't connect from the same computer

- Make sure the server console shows **"Done!"** before trying to connect.
- Use `localhost` or `127.0.0.1` as the server address, not your external IP.
- Default port is `25565`. If you changed it, use `localhost:PORT`.

### Friends on the same Wi-Fi can't connect

- Find your local IP:
  - Windows: open Command Prompt → `ipconfig` → look for **IPv4 Address** (usually `192.168.x.x`)
  - macOS: `ifconfig` → look for `inet` under your active interface
- Give them `192.168.x.x:25565` (replace with your actual IP).
- Make sure Windows Firewall allowed Java through when it prompted you. If you
  dismissed the prompt, see **Firewall** below.

### Friends over the internet can't connect (no tunnel)

Without a tunnel or port forward, external connections will not reach your
server. Options:

1. **Playit.gg (easiest):** See `playit_setup.md`.
2. **Port forwarding:** Log in to your router and forward external TCP port
   `25565` to your local IP on port `25565`. Google your router model +
   "port forwarding" for instructions.

---

## Firewall

### Windows Firewall is blocking the server

When Java first runs, Windows may ask if you want to allow it through the
firewall. If you clicked "Cancel" or "Block":

1. Open **Windows Security** → **Firewall & network protection**
2. Click **Allow an app through firewall**
3. Click **Change settings** → **Allow another app**
4. Browse to your `java.exe` (usually in `C:\Program Files\Eclipse Adoptium\...`)
5. Add it and allow both Private and Public networks.

**Or use PowerShell (run as Administrator):**
```powershell
New-NetFirewallRule -DisplayName "Minecraft Server" `
    -Direction Inbound -Protocol TCP -LocalPort 25565 -Action Allow
```

---

## Playit.gg

### "No agent connected" in the Playit dashboard

The Playit app is not running on your PC.

**Fix:** Open `playit.exe` (or run `./playit-...` in terminal). Leave it open
while friends are playing.

### Friends get "Connection refused" through Playit address

Start order matters:

1. Start Minecraft server first (wait for **"Done!"**)
2. Then start Playit

### Playit address changes every session

Create a free account at https://playit.gg to get a permanent address.

### Wrong game port in Playit

In Playit settings, set **Local Port** to the same value as `port` in
`config/server-config.json` (default `25565`).

---

## Backups

### Backup says "No world folders found"

The server has not run yet (no world has been generated).

**Fix:** Start the server once, wait for **"Done!"**, then stop it with `stop`.
Run backup again.

### "session.lock" warning during backup

This is normal if the server is still running. The lock file is skipped
automatically. All other world data is backed up safely.

### Restoring a backup

1. Stop the server (type `stop` in the server console).
2. Delete or rename `server/world`, `server/world_nether`, `server/world_the_end`.
3. Extract the desired `.zip` from `backups/` into the `server/` directory.
4. Start the server.

---

## Performance

### The server is laggy

- Increase `ram_max` in `config/server-config.json` (try `"6G"` or `"8G"`) and
  re-run setup.
- Reduce `view_distance` (e.g. `8` instead of `10`).
- Check that no other heavy programs are running on your PC.
- The server needs a decent CPU — it is single-threaded for world simulation.

### High CPU usage

This is normal during initial world generation or when many chunks are loaded.
It should settle down after a few minutes of normal play.

---

## Still stuck?

1. Check the server log at `server/logs/latest.log` for error messages.
2. Search the error message on Google — the Minecraft / PaperMC community is
   very large and most problems have been solved before.
3. PaperMC Discord: https://discord.gg/papermc
