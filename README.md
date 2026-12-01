<div align="center">

```
██╗    ██╗██╗███████╗██╗   ██╗██╗  ██╗
██║    ██║██║██╔════╝██║   ██║╚██╗██╔╝
██║ █╗ ██║██║█████╗  ██║   ██║ ╚███╔╝
██║███╗██║██║██╔══╝  ██║   ██║ ██╔██╗
╚███╔███╔╝██║██║     ╚██████╔╝██╔╝ ██╗
 ╚══╝╚══╝ ╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═╝
```

**WiFuX v2.0** — WPS Security Auditing Tool for Android / Termux

[![Version](https://img.shields.io/badge/version-2.0-brightgreen)](https://github.com/Ibrahim404-cyber/WiFuX/releases)
[![Platform](https://img.shields.io/badge/platform-Android%20%2F%20Termux-blue)](https://termux.dev)
[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=Ibrahim404-cyber.wifux)](https://github.com/Ibrahim404-cyber/WiFuX)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

</div>

---

## Overview

WiFuX is a WPS (Wi-Fi Protected Setup) security auditing tool built for Android devices running Termux. It automates Pixie Dust and Bruteforce attacks against WPS-enabled routers, allowing security researchers and network administrators to evaluate the strength of their own wireless infrastructure.

WiFuX v2.0 is a complete rewrite of the original v1 engine, introducing a global command system, session management, reporting, improved stability, and a built-in interactive help guide — all optimized for Android / Termux.

> This tool is intended for authorized security testing only. Only use it on networks you own or have explicit permission to test.

---

## Requirements

- Android device with root access (Magisk or KernelSU)
- [Termux](https://f-droid.org/en/packages/com.termux/) installed (from fdroid. not from playstore)
- Root-capable WiFi adapter (internal wlan0 or external)

---

## Installation

WiFuX v2.0 installs globally. Once set up, you can run it from any directory using the `wifux` command.

### Method 1 — One Command (Recommended)

```bash
curl -sLo installer.sh https://raw.githubusercontent.com/Ibrahim404-cyber/WiFuX/main/installer.sh && bash installer.sh
```

This will automatically update packages, install all dependencies, clone the repository, and register the `wifux` global command.

### Method 2 — Manual

```bash
pkg update && pkg upgrade -y
pkg install root-repo git tsu python wpa-supplicant pixiewps iw -y
git clone https://github.com/Ibrahim404-cyber/WiFuX
cd WiFuX
chmod +x installer.sh
bash installer.sh
```

---

## Commands

| Command | Description |
|---|---|
| `wifux` | Run WiFuX with default settings (wlan0 + Pixie Dust) |
| `wifux menu` | Open WiFuX interactive menu without auto-attack |
| `wifux old` | Run the legacy engine (w1.py) with wlan0 |
| `wifux update` | Pull latest updates from GitHub |
| `wifux help` | Open the built-in interactive help guide |
| `wifux fix` | Fix root / superuser issues |
| `wifux contact` | Contact the developer |
| `wifux vuln-update` | Update the community vulnerable-router model list |
| `wifux vuln-contribute` | Export your local router models to contribute (no credentials) |

> The community vulnerable-router list **auto-syncs when you launch** WiFuX (at most once/24h).
> Disable it with `--no-autoupdate`. Only public router model names are fetched — never credentials.

---

## Usage

**Default run — scan nearby networks and attack:**
```bash
wifux
```

**Pixie Dust on a specific router:**
```bash
wifux -i wlan0 -b <BSSID> -K
```

**Bruteforce on a specific router:**
```bash
wifux -i wlan0 -b <BSSID> -B
```

**Pixie Dust without touching Android WiFi settings:**
```bash
wifux -i wlan0 -K --dts
```

**Resume a previous session:**
```bash
wifux --list-sessions
wifux -i wlan0 --resume-session <BSSID>
```

**Generate an HTML report:**
```bash
wifux -i wlan0 -b <BSSID> -K --html-report
```

For the full argument reference, run `wifux help` and select option 5.

---

## Troubleshooting

**"No superuser binary detected"**

Run the built-in fix first:
```bash
wifux fix
```

If the issue persists, use the dedicated fix script:
```bash
curl -sO https://raw.githubusercontent.com/Ibrahim404-cyber/fix-termux-root/main/fix.sh && chmod +x fix.sh && ./fix.sh
```

Manual solutions: [github.com/Ibrahim404-cyber/fix-termux-root](https://github.com/Ibrahim404-cyber/fix-termux-root)

---

**Common issues and fixes**

| Problem | Fix |
|---|---|
| "Run it as root" error | Run `su` first, then retry |
| "Unable to up interface" | Check interface name with `ip link show` |
| wpa_supplicant crash | Run `pkill wpa_supplicant`, then retry |
| No WPS networks found | Disable Location/GPS, toggle WiFi off and on |
| Router keeps locking | Add `-d 3` delay or use `--lock-delay 120` |
| WiFi rfkill blocked | Use `--handle-rfkill` or run `rfkill unblock wifi` |
| Pixie Dust not working | Router may not be vulnerable — switch to Bruteforce (`-B`) |

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a full list of changes between versions.

---

## Disclaimer

WiFuX is provided for educational and authorized penetration testing purposes only. You are solely responsible for ensuring you have permission to test any network. The author is not liable for any misuse, damage, or legal consequences resulting from the use of this tool.

---

## Screenshots

![WiFuX terminal](public/Screenshot_20261201_102908_Termux.jpg)

---

## Contributing

Want to help? Two ways:

- **Add vulnerable router models** — run `wifux vuln-contribute` (models only, no credentials) and open a Pull Request, or use the **"Add a vulnerable router model"** issue form.
- **Code** — bug fixes, features and report/UI improvements are welcome.

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for the rules.

> ⚠️ Never share BSSID, SSID, WiFi passwords or location. Only public router **model** names are accepted.

---

## License

This project is licensed under the **GNU General Public License v3.0** — see [LICENSE](LICENSE).

Based on OneShotPin (c) 2017 by [rofl0r](https://github.com/rofl0r).

---

## Author

**Ibrahim Khalil (IK)**

| Platform | Link |
|---|---|
| GitHub | [Ibrahim404-cyber](https://github.com/Ibrahim404-cyber) |
| Facebook | [Ibrahim Khalil](https://www.facebook.com/61591683261325) |
| Website | [ibrahimkholil.bio.link](https://ibrahimkholil.bio.link) |

Honorable mentions include: rofl0r, Rayhan, Alamin, Sojib, Sanji, Mustakin, Sakib, rizzi

---

<div align="center">
If WiFuX has been useful, consider leaving a star on GitHub.<br>
It helps the project grow and encourages further development.
</div>
