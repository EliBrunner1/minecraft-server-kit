# minecraft-server-kit

A plug-and-play Minecraft Java server that runs on your PC.  
One setup command → server running in minutes.

**Supports:** Windows · macOS · Linux  
**Server software:** [PaperMC](https://papermc.io) (optimised, plugin-compatible)  
**Optional tunnel:** [Playit.gg](https://playit.gg) — friends join without port forwarding

---

## Requirements

| Requirement | Where to get it |
|-------------|-----------------|
| **Java 21+** | https://adoptium.net/temurin/releases/?version=21 |
| **Python 3.8+** | https://www.python.org/downloads/ (usually pre-installed on macOS/Linux) |
| **~500 MB disk** | For PaperMC + world data |
| **2–8 GB RAM** | Configurable in `config/server-config.json` |

> **Windows users:** When installing Java, leave all default options checked —
> especially "Set JAVA_HOME" and "Add to PATH".

---

## Quick Start

### Step 1 — Get the files

Download this repo as a ZIP (green **Code** button → **Download ZIP**) and
extract it anywhere, or clone it:

```
git clone https://github.com/YOUR_USERNAME/minecraft-server-kit.git
cd minecraft-server-kit
```

### Step 2 — (Optional) Customise your server

Edit `config/server-config.json` before setup:

```json
{
  "server_name": "My Server",
  "ram_max": "4G",
  "max_players": 10,
  "difficulty": "hard"
}
```

Full list of options: see [Configuration](#configuration) below.

### Step 3 — Run setup

**Windows** (Command Prompt or PowerShell):
```
python scripts\setup.py
```

**macOS / Linux** (Terminal):
```
python3 scripts/setup.py
```

Setup will:
- Check that Java 21+ is installed
- Download the latest stable PaperMC jar
- Create `server/server.properties`
- Ask you to accept the Minecraft EULA
- Generate `server/start.bat` and `server/start.sh`

### Step 4 — Start the server

**Windows:** Double-click `server\start.bat`  
**macOS / Linux:** 
```
cd server && ./start.sh
```

Wait for the line:  
```
[ServerMain/INFO]: Done (Xs)! For help, type "help"
```

### Step 5 — Join

Open Minecraft → **Multiplayer** → **Direct Connection**  
Server address: `localhost`

---

## Inviting Friends

### Same building / Wi-Fi

Find your local IP:
- **Windows:** Open Command Prompt → `ipconfig` → look for *IPv4 Address* (like `192.168.1.42`)
- **macOS:** System Preferences → Network, or `ifconfig` in Terminal

Give friends your local IP: `192.168.1.42:25565`

### Over the internet — Playit.gg (no port forwarding needed)

1. Download Playit: https://playit.gg/download
2. Run Playit and complete the quick setup.
3. Add a **Minecraft Java** tunnel pointing at local port `25565`.
4. Playit gives you a free address like `abc123.mc.ply.gg`.
5. Share that address with friends.
6. Always start your server **before** starting Playit.

Full instructions: **[playit_setup.md](playit_setup.md)**

> Without Playit or port forwarding, friends outside your local network
> cannot connect.

---

## Configuration

Edit `config/server-config.json` and re-run `python scripts/setup.py` to apply changes.

| Key | Default | Description |
|-----|---------|-------------|
| `server_name` | `"My Minecraft Server"` | Displayed in the server list |
| `ram_min` | `"1G"` | Minimum RAM allocated to the server |
| `ram_max` | `"4G"` | Maximum RAM allocated to the server |
| `port` | `25565` | Port the server listens on |
| `difficulty` | `"normal"` | `peaceful` · `easy` · `normal` · `hard` |
| `gamemode` | `"survival"` | `survival` · `creative` · `adventure` · `spectator` |
| `max_players` | `20` | Maximum concurrent players |
| `whitelist` | `false` | `true` to only allow listed players |
| `online_mode` | `true` | `false` for offline/cracked clients (not recommended) |
| `motd` | `""` | Message shown below server name in the list |
| `level_name` | `"world"` | World folder name |
| `view_distance` | `10` | Chunk render distance (lower = better performance) |

**RAM guide:**
| Players | Recommended `ram_max` |
|---------|----------------------|
| 1–3 | `2G` |
| 4–8 | `4G` |
| 9–15 | `6G` |
| 16+ | `8G` |

---

## Backups

**Manual backup** (saves to `backups/world-DATE-TIME.zip`):
```
python scripts/backup.py
```

**Auto-backup** (runs every 30 minutes in the background):
```
python scripts/backup.py --auto --interval 30
```

**List existing backups:**
```
python scripts/backup.py --list
```

The last 10 backups are kept automatically. Older ones are deleted.

**Restore:** Stop the server → delete world folders in `server/` → extract a
backup zip into `server/` → start the server.

---

## Common Server Commands

Type these in the server console window:

| Command | What it does |
|---------|-------------|
| `stop` | Safely stops the server |
| `op PlayerName` | Give a player admin (operator) status |
| `whitelist add PlayerName` | Add a player to the whitelist |
| `whitelist on` | Enable whitelist enforcement |
| `gamemode creative PlayerName` | Change a player's gamemode |
| `time set day` | Set the world time to day |
| `difficulty hard` | Change difficulty live |

---

## File Structure

```
minecraft-server-kit/
├── README.md               ← You are here
├── troubleshooting.md      ← Common problems and fixes
├── playit_setup.md         ← Playit.gg step-by-step guide
├── .gitignore
│
├── config/
│   └── server-config.json  ← Edit your settings here
│
├── scripts/
│   ├── setup.py            ← Run this once to set everything up
│   ├── download_paper.py   ← Downloads the PaperMC jar
│   ├── backup.py           ← World backup utility
│   └── check_java.py       ← Java version checker
│
├── server/                 ← Everything the server needs lives here
│   ├── start.bat           ← Windows launcher (generated by setup.py)
│   ├── start.sh            ← macOS/Linux launcher (generated by setup.py)
│   ├── paper.jar           ← Downloaded by setup.py (not in git)
│   ├── eula.txt            ← Created by setup.py after you accept
│   ├── server.properties   ← Generated from your config
│   └── world/              ← Your world data (not in git)
│
└── backups/                ← Backup zips saved here (not in git)
```

---

## Updating PaperMC

To download the latest PaperMC build:
```
python scripts/download_paper.py
```

Or just re-run setup — it will ask if you want to re-download.

---

## Problems?

See **[troubleshooting.md](troubleshooting.md)** for solutions to:

- Java not found / wrong version
- Port already in use
- EULA errors
- Firewall blocking connections
- Friends can't connect
- Playit issues
- Performance / lag

---

## License

This kit (scripts, configs, docs) is released under the MIT License.  
Minecraft and PaperMC are subject to their own licenses.
