# Seefetch

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![PyPI](https://img.shields.io/pypi/v/seefetch?color=3775A9&logo=pypi&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![Dependencies](https://img.shields.io/badge/Dependencies-Colorama%20%7C%20psutil%20%7C%20platformdirs-blue)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Hackatime](https://hackatime.hackclub.com/api/v1/badge/U09TNMQ9MCZ/project/sysfetch)

## About

**Seefetch** is a small Python tool that displays information about your computer.

Inspired by tools like [neofetch](https://github.com/dylanaraps/neofetch).

# Example

![s1](screenshots/example1.png)

## Installation

Install from PyPI using pip:

```bash
pip install seefetch
```

## Usage

Run the tool from your terminal:

```bash
seefetch
```

## Customization

You can customize the colors, displayed system information, and ASCII art through the `config.ini` file .

### Configuration file location

The configuration file is automatically generated on the first run.

| Operating system | Location |
|---|---|
| Windows | `%LOCALAPPDATA%\seefetch\config.ini` |
| Linux | `~/.config/seefetch/config.ini` |
| macOS | `~/Library/Application Support/seefetch/config.ini` |

### Available colors

| Color | Config value |
|---|---|
| Red | `red` |
| Green | `green` |
| Blue | `blue` |
| Yellow | `yellow` |
| White | `white` |
| Black | `black` |

Colors can be configured separately for labels, values, and ASCII art.

Set your preferred ASCII art in `config.ini`:

```ini
[ascii]
art = blahaj
```

Available values: `auto`(the default value that sets the logo depending on your OS), `tux`, `blahaj`, `windows`, `apple`.

## Requirements

- Python 3.10 or newer
- [Colorama](https://pypi.org/project/colorama/)
- [psutil](https://pypi.org/project/psutil/)
- [platformdirs](https://pypi.org/project/platformdirs)

Dependencies are installed automatically when installing through pip.

## Supported Platforms

- Windows
- Linux
- macOS

## Credits

ASCII art creators:

| Artwork | Creator |
|---|---|
| Tux | Przemek Borys |
| Blåhaj | Tom Youderian |
| Windows | jgs |
| Apple | Me |

## License

This project is licensed under the [MIT License](LICENSE).
