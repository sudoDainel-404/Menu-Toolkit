"""
Menu Toolkit -- a cross-platform (Windows / Linux / macOS) collection of
39 small network, system and security tools behind one menu.

Every tool is imported lazily, only when it is actually chosen: picking
'1. ping' never pulls in cryptography, psutil or anything the other 38
tools need, so the menu itself starts instantly.
"""
import importlib

from core.common import clear_screen, run_menu
from utils.banner import print_banner

# (menu key, label, "module.path", "function_name")
NETWORK_TOOLS = [
    ("1", "ping", "modules.network.pingip", "ping"),
    ("2", "portscan", "modules.network.portscan", "portscan"),
    ("3", "whois", "modules.network.whois_lookup", "whois"),
    ("4", "http_headers", "modules.network.http_headers", "http_headers"),
    ("5", "ssl_checker", "modules.network.ssl_checker", "ssl_checker"),
    ("6", "dns_lookup", "modules.network.dns_lookup", "dns_lookup"),
    ("7", "speedtest", "modules.network.speedtest", "speedtest"),
    ("8", "ping_sweep", "modules.network.ping_sweep", "ping_sweep"),
    ("9", "wifi_info", "modules.network.wifi_info", "wifi_info"),
    ("10", "packet_sniffer", "modules.network.packet_sniffer", "packet_sniffer"),
    ("11", "tcp_check", "modules.network.tcp_check", "tcp_check"),
    ("12", "network_monitor", "modules.network.network_monitor", "network_monitor"),
    ("13", "http_server", "modules.network.http_server", "http_server"),
    ("14", "ip_blacklist", "modules.network.ip_blacklist", "ip_blacklist"),
    ("15", "site_monitor", "modules.network.site_monitor", "site_monitor"),
    ("16", "port_forward_check", "modules.network.port_forward_check", "port_forward_check"),
    ("17", "local_info", "modules.network.local_info", "local_info"),
    ("18", "domain_expiry", "modules.network.domain_expiry", "domain_expiry"),
    ("19", "dns_full", "modules.network.dns_full", "dns_full"),
    ("20", "robots_sitemap", "modules.network.robots_sitemap", "robots_sitemap"),
    ("21", "lan_transfer", "modules.network.lan_transfer", "lan_transfer"),
    ("22", "email_records", "modules.network.email_records", "email_records"),
    ("23", "file_download", "modules.network.file_download", "file_download"),
    ("24", "mtu_finder", "modules.network.mtu_finder", "mtu_finder"),
]

SYSTEM_TOOLS = [
    ("1", "system_info", "modules.system.system_info", "system_info"),
    ("2", "process_viewer", "modules.system.process_viewer", "process_viewer"),
    ("3", "open_connections", "modules.system.open_connections", "open_connections"),
    ("4", "disk_usage", "modules.system.disk_usage", "disk_usage"),
    ("5", "usb_devices", "modules.system.usb_devices", "usb_devices"),
]

SECURITY_TOOLS = [
    ("1", "crypto_tool", "modules.security.crypto_tool", "crypto_tool"),
    ("2", "hash_tool", "modules.security.hash_tool", "hash_tool"),
    ("3", "password_tool", "modules.security.password_tool", "password_tool"),
    ("4", "security_audit", "modules.security.security_audit", "security_audit"),
    ("5", "url_safety", "modules.security.url_safety", "url_safety"),
    ("6", "hosts_check", "modules.security.hosts_check", "hosts_check"),
    ("7", "email_header", "modules.security.email_header", "email_header"),
    ("8", "startup_viewer", "modules.security.startup_viewer", "startup_viewer"),
    ("9", "token_generator", "modules.security.token_generator", "token_generator"),
    ("10", "totp_tool", "modules.security.totp_tool", "totp_tool"),
]


def _lazy(module_path, func_name):
    """Build a zero-arg callable that imports `module_path` only when run."""
    def call():
        module = importlib.import_module(module_path)
        getattr(module, func_name)()
    return call


def _build_options(tools):
    return {key: (label, _lazy(module_path, func_name)) for key, label, module_path, func_name in tools}


def network_menu():
    run_menu("Network Menu", _build_options(NETWORK_TOOLS))


def system_menu():
    run_menu("System Menu", _build_options(SYSTEM_TOOLS))


def security_menu():
    run_menu("Security Menu", _build_options(SECURITY_TOOLS))


def main():
    clear_screen()
    print_banner()

    run_menu("Main Menu", {
        "1": (f"network menu ({len(NETWORK_TOOLS)})", network_menu),
        "2": (f"system menu ({len(SYSTEM_TOOLS)})", system_menu),
        "3": (f"security menu ({len(SECURITY_TOOLS)})", security_menu),
    })
    print("bye")


if __name__ == "__main__":
    main()
