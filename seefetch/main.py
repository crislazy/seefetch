from colorama import Fore, Style, init
import psutil
from datetime import datetime
import getpass
import socket
import platform
from itertools import zip_longest
import configparser
from platformdirs import user_config_dir
from pathlib import Path
import ipaddress

CONFIG_DIR = Path(user_config_dir("seefetch", appauthor=False))
CONFIG_FILE = CONFIG_DIR / "config.ini"

init() # Initialize colorama

# Simpler coloring helper
def color(color, text):
    colors = {
        "red": Fore.RED,
        "green": Fore.GREEN,
        "blue": Fore.BLUE,
        "yellow": Fore.YELLOW,
        "white": Fore.WHITE,
        "black": Fore.BLACK
    }

    return f"{colors.get(color.lower(), '')}{text}{Style.RESET_ALL}"

# Config file
def get_config():
    config = configparser.ConfigParser()

    config["display"] = {
        "show_user": "yes",
        "show_os": "yes",
        "show_kernel": "yes",
        "show_uptime": "yes",
        "show_memory": "yes",
        "show_ip": "yes"
    }

    config["ascii"] = {
        "art": "auto"
    }

    config["colors"] = {
        "labels": "blue",
        "values": "white",
        "art": "blue"
    }

    config["debug"] = {
        "enabled": "no",
        "username": "",
        "hostname": ""
    }

    if not CONFIG_FILE.exists():
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)

        with CONFIG_FILE.open("w") as file:
            config.write(file)
    else:
        config.read(CONFIG_FILE)

    return config


# ASCII Arts
def get_ascii(name):
    ascii_arts = {
'tux': r"""
        .--.
       |o_o |
       |:_/ |
      //   \ \
     (|     | )
    /'\_   _/`\
    \___)=(___/
""",
'blahaj': r"""
\.          |\
   \`.___---~~  ~~~--_
   //~~----___  (_o_-~
  '           |/'
""",
'windows': r"""
           _.-;;-._
    '-..-'|   ||   |
    '-..-'|_.-;;-._|
    '-..-'|   ||   |
    '-..-'|_.-''-._|
""",
'apple': r"""⠀⠀⠀⠀⠀⠀⠀⣰⣿⡿
⠀⠀⠀⣀⣀⡀⠀⠿⢛⣀⣀⡀
⠀⣴⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⡷
⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄
⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃
⠀⠈⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃
⠀⠀⠀⠙⠛⠋⠉⠈⠉⠛⠋⠁
"""
    }

    creator = {
        'tux': "Przemek Borys",
        'blahaj': "Tom Youderian",
        'windows': "jgs",
        'apple': "Cris"
    }

    return ascii_arts[name.lower()], creator[name.lower()]

# Uptime
def get_uptime():
    uptime = datetime.now() - datetime.fromtimestamp(psutil.boot_time())
    days = uptime.days
    hours, rem = divmod(uptime.seconds, 3600)
    mins = rem // 60
    return f"{days}d {hours}h {mins}m" if days else f"{hours}h {mins}m"

# Gets IP
def get_ips():
    interfaces = psutil.net_if_addrs()
    netinfo = []

    for interface, adresses in interfaces.items():
        for address in adresses:
            if address.family == socket.AF_INET:
                ip = ipaddress.ip_address(address.address)

                if ip.is_loopback or ip.is_link_local:
                    continue

                netinfo.append((interface, str(ip)))

    return netinfo

network_info = get_ips()
username = getpass.getuser()
hostname = socket.gethostname()
system = platform.system()
kernel = platform.release()
uptime = get_uptime()

ram = psutil.virtual_memory()
ram_info = f"{round(ram.used / 1024**2)} MiB / {round(ram.total / 1024**2)} MiB"

# Gets OS
if system == "Linux":
    try:
        os = platform.freedesktop_os_release()["PRETTY_NAME"]
    except OSError:
        os = "Unknown Linux"
    ascii_sys = "tux"
elif system == "Windows":
    os = f"Windows {platform.release()}"
    ascii_sys = "windows"
elif system == "Darwin":
    os = f"macOS {platform.mac_ver()[0]}"
    ascii_sys = "apple"
else:
    os = system
    ascii_sys = "blahaj"

# Main Function
def main():
    config = get_config()
    c1 = config["colors"]["labels"]
    c2 = config["colors"]["values"]
    c3 = config["colors"]["art"]

    ascii = config["ascii"]["art"]
    if ascii == "auto":
        ascii_selected = ascii_sys
    else:
        ascii_selected = ascii
    art, creator = get_ascii(ascii_selected)

    info = []

    if config["debug"].getboolean("enabled"):
        u = config["debug"].get("username")
        h = config["debug"].get("hostname")
        info.append(f"{color(c1, f'{u}@{h}')}")
    elif config["display"].getboolean("show_user"):
        info.append(f"{color(c1, f'{username}@{hostname}')}")

    info.append("-------------------------")

    if config["display"].getboolean("show_os"):
        info.append(f"{color(c1, 'OS:')} {color(c2, os)}")
    if config["display"].getboolean("show_kernel"):
        info.append(f"{color(c1, 'Kernel:')} {color(c2, kernel)}")
    if config["display"].getboolean("show_uptime"):
        info.append(f"{color(c1, 'Uptime:')} {color(c2, uptime)}")
    if config["display"].getboolean("show_memory"):
        info.append(f"{color(c1, 'Memory:')} {color(c2, ram_info)}")
    if config["display"].getboolean("show_ip"):
        for interface,adress in network_info:
            info.append(f"{color(c1, f'Local IP ({interface}):')} {color(c2, adress)}")

    info.append("")
    info.append(f"{color(c1, 'Art by:')} {color(c2, creator)}")

    art_lines = art.splitlines()

    for art_line, info_line in zip_longest(art_lines, info, fillvalue=""):
        print(f"{color(c3, art_line.ljust(22))}  {info_line}")

if __name__ == "__main__":
    main()
