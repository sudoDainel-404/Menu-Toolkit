# 🧰 Menu Toolkit

A single terminal menu in front of **39 small, self-contained network, system
and security tools** -- for Windows, Linux and macOS. Almost everything works
with just the Python standard library; two tools get extra features if
`psutil` and `cryptography` are installed, and fall back gracefully if not.

> **Current version:** `2.0.0` -- a ground-up restructure of the project
> (see [What changed in 2.0.0](#-what-changed-in-200) below).

## 📦 Installation

Requires **Python 3.10+** (the menus use `match`/`case`).

```bash
git clone https://github.com/sudoDaniel-404/Menu-Toolkit.git
cd Menu-Toolkit
pip install -r requirements.txt   # optional, see below
```

## 🚀 Running it

| Platform | Command |
|---|---|
| Linux / macOS | `python3 main.py` or `./run.sh` |
| Windows | `python main.py`, or double-click `run.bat` |

`run.bat` exists because double-clicking a `.py` file directly closes the
console the instant the program exits, before you can read anything; it also
checks that Python is on `PATH` and tells you where to get it if not.

Every tool is imported **lazily** -- only when you actually select it from the
menu -- so opening the menu itself never pulls in `psutil`/`cryptography` or
pays the startup cost of all 39 tools just to show the first screen.

## ✨ Tools (39)

### 🌐 Network (24)
`ping` · `portscan` · `whois` · `http_headers` · `ssl_checker` · `dns_lookup` ·
`speedtest` · `ping_sweep` · `wifi_info` · `packet_sniffer` · `tcp_check` ·
`network_monitor` · `http_server` · `ip_blacklist` · `site_monitor` ·
`port_forward_check` · `local_info` · `domain_expiry` · `dns_full` ·
`robots_sitemap` · `lan_transfer` · `email_records` · `file_download` ·
`mtu_finder`

### 🖥️ System (5)
`system_info` · `process_viewer` · `open_connections` · `disk_usage` ·
`usb_devices`

### 🔒 Security (10)
`crypto_tool` · `hash_tool` · `password_tool` · `security_audit` ·
`url_safety` · `hosts_check` · `email_header` · `startup_viewer` ·
`token_generator` · `totp_tool`

Every tool is read-only unless its own prompts say otherwise (e.g. `crypto_tool`
writing an encrypted file you asked for, `secure_delete`-style overwrites you
explicitly confirm). `security_audit` and the WHOIS/WiFi/USB tools only read
system state; nothing is changed without you asking for it.

## ⚙️ Optional dependencies

```bash
pip install psutil cryptography
```

| Package | Used by | Without it |
|---|---|---|
| `psutil` | `system_info`, `process_viewer`, `open_connections`, `network_monitor`, `local_info`, `security_audit` | Falls back to a simpler method, or that one section is skipped with a note |
| `cryptography` | `crypto_tool`, `totp_tool`, `token_generator`'s encrypted vault | Prints "cryptography is not installed" for only the encryption-dependent options; everything else in those tools still works |

## 📁 Project structure

```
MenuToolkit/
├── main.py              # categorized menu, lazy-imports every tool
├── version.py
├── requirements.txt
├── pyproject.toml
├── run.sh / run.bat
├── core/
│   └── common.py        # the ONE shared helper module (input, HTTP, formatting, run_menu)
├── utils/
│   ├── colors.py        # ANSI color helper (auto-disables for pipes / NO_COLOR)
│   └── banner.py        # the startup banner
└── modules/
    ├── network/          # 24 tools + dns_client.py / redirect_tracer.py (internal helpers)
    ├── system/           # 5 tools
    └── security/         # 10 tools
```

Nothing in `modules/system` or `modules/security` reaches into
`modules/network` for a helper (or vice versa) any more -- anything shared
across categories lives in `core/common.py`, imported the same way everywhere.

## 🛠️ What changed in 2.0.0

This version is a full restructure of the original project, done for
correctness, cross-platform behavior and consistency rather than new
features. Every tool's actual functionality is unchanged except where a real
bug is listed below.

**Fixed bugs:**
- **`pingip.py` (the `ping` tool) used `os.system(f"ping -n 4 {host}")`** --
  user input was interpolated straight into a shell command (a shell-injection
  hole) and the `-n` flag is Windows-only syntax, so the tool never actually
  worked on Linux/macOS. Rewritten to build an argument list per OS and run it
  with `subprocess.run` (no shell involved), after validating the host the
  same way every other network tool does.
- **`ping_sweep.py` passed the wrong timeout units on macOS.** BSD/macOS
  `ping -W` takes *milliseconds*; Linux's `-W` takes whole *seconds*. The code
  only had the Linux branch, so on macOS every ping's timeout was effectively
  ~1 millisecond and hosts would wrongly show as down. Added a real macOS
  branch (this project's `mtu_finder.py` already had the same fix -- it just
  hadn't been applied here too).
- **`security/url_safety.py`'s "follow redirects" feature was permanently
  disabled.** It tried to import `network.redirect_tracer`, a module that was
  never actually created, so the `try/except ImportError` always failed
  silently. Implemented `modules/network/redirect_tracer.py` (HEAD-only,
  no page body is ever downloaded) so the feature now works as the tool's own
  docstring always described it.

**Restructuring:**
- Replaced `network/common.py` (imported by unrelated `security/*` and
  `system/*` files -- a layering smell) with a neutral `core/common.py`.
- Removed 4 duplicate re-implementations of `format_bytes`, 3 of `clean_path`,
  and 1 of `ask()`/`ask_yes()`/`ask_int()` that had drifted slightly out of
  sync across files; every tool now calls the one shared version.
- Removed `usb_device_inspector.py`, an older tool fully superseded by the
  newer `usb_devices.py` that was still sitting in the repo unused.
- `main.py` no longer eagerly imports all 39 tools (and therefore `psutil`
  and `cryptography`) just to display a menu -- every tool is imported on
  first use via `core.common.run_menu`, which already existed in the project
  but nothing had actually been wired up to use it. 7 tools that each
  hand-rolled their own `while True` + `match choice` submenu loop
  (`disk_usage`, `process_viewer`, `open_connections`, `password_tool`,
  `hash_tool`, `crypto_tool`, plus the 3-level main menu itself) now all use
  that same shared menu runner, so behavior (back/exit keys, invalid-input
  messages, a crashing tool returning to the menu instead of closing the app)
  is identical everywhere instead of being reimplemented slightly differently
  per file.
- Added `pyproject.toml`, `LICENSE` (MIT), `run.sh`/`run.bat`, and this
  README -- none of which existed in the repository before.

## 📌 Known limitations

- Built and tested on Linux. The Windows- and macOS-specific branches (WiFi
  info, USB inspection, Defender/BitLocker/FileVault checks, UAC/RDP registry
  reads, etc.) are logically straightforward translations of commands this
  project already ran successfully on those platforms before this restructure,
  but a sandboxed Linux container has no way to execute them live. If
  something behaves differently than before on Windows or macOS, please open
  an issue with the exact error.
- `packet_sniffer` needs elevated privileges (administrator/root) on every OS
  to open a raw socket -- this is an operating-system requirement, not a bug.
- `security_audit`'s disk-encryption check is informational only on Linux,
  since there is no single standard equivalent of BitLocker/FileVault to query
  (it depends on how LUKS was set up).

## 📜 License

MIT -- see [LICENSE](LICENSE).
