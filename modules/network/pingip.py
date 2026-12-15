"""Simple reachability ping: 4 echo requests to a host, no shell involved."""
import subprocess

from core.common import IS_MAC, IS_WINDOWS, ask, clean_host


def ping():
    """Ping a host 4 times and report reachable/unreachable (menu entry point)."""
    raw = ask("Please enter an IP or domain: ")
    host = clean_host(raw)
    if not host:
        print(f"[!] '{raw}' does not look like a valid host.")
        return

    if IS_WINDOWS:
        cmd = ["ping", "-n", "4", host]
    elif IS_MAC:
        cmd = ["ping", "-c", "4", host]
    else:
        cmd = ["ping", "-c", "4", host]

    try:
        # No shell=True and no string interpolation: `host` already passed
        # validation, and subprocess.run with a list never goes through a shell.
        result = subprocess.run(cmd)
    except (OSError, subprocess.SubprocessError) as error:
        print(f"[!] Could not run ping: {error}")
        return

    if result.returncode == 0:
        print(f"[+] {host} ==> Host is reachable")
    else:
        print(f"[-] {host} ==> Host is unreachable")
