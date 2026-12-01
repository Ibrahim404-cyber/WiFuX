# Contributing to WiFuX

Thanks for helping! There are two ways to contribute.

## 1. Add vulnerable router models (easiest)

WiFuX keeps a community list of **public router model names** known to be WPS / Pixie Dust
vulnerable, in [`vulnwsc.txt`](vulnwsc.txt). More models = better detection for everyone.

**Option A — Pull Request**
```bash
# after using WiFuX on your own (authorized) networks:
wifux vuln-contribute        # writes contribute_vulnwsc.txt (models only)
```
Then paste those lines into `vulnwsc.txt` and open a Pull Request.

**Option B — Issue**
Open the **"Add a vulnerable router model"** issue form and fill in the model.

**Option C — pull the latest list**
```bash
wifux vuln-update            # merge the community list into your local vulnwsc.txt
```

### Rules (important)
- Add **router model names only** (e.g. `Archer C20 5.0`, `TL-WR841N 14.0`).
- **Never** include a BSSID, SSID, WiFi password/PSK, GPS location, or anything from a
  specific person's network. Those are private and will be rejected.
- Keep lines unique and one-per-line.

## 2. Code contributions

Bug fixes, new features, UI/report improvements are welcome.

- Keep changes focused and test them (`python3 main.py -h`, `bash -n installer.sh`).
- Describe what you changed and why in the PR.

## Ethics

WiFuX is for **authorized security testing only** — your own networks or ones you have
explicit written permission to test. Do not use it against networks you do not own.

---

Stay With IK.
