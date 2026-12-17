# WiFi-Manager-CLI

A simple Python-based Windows command-line tool to view all saved Wi-Fi networks and retrieve their locally stored passwords.

## Features

- **Show All Saved Wi-Fis:** Displays all Wi-Fi profiles saved on your Windows computer.
- **Show Saved Wi-Fi Passwords:** Retrieves and displays passwords stored in Windows Wi-Fi profiles, where accessible.
- **Simple CLI Interface:** Easy-to-use menu with three options.
- **Standalone EXE:** Can be packaged into a Windows executable using PyInstaller.
- **No External Python Libraries:** Uses Python's built-in modules and Windows networking utilities.

## Preview

```text
==========================================
           WIFI MANAGER CLI
==========================================

[1] Show All Saved Wi-Fis
[2] Show Saved Wi-Fi Passwords
[3] Exit

Choose an option:
```

## Requirements

- Windows 10 / Windows 11
- Python 3.8 or later (for running from source)
- PyInstaller (optional, for creating an EXE)

## Installation

**1. Clone the repository**

```bash
git clone "https://github.com/YOUR-USERNAME/WiFi Manager-CLI.git"
```

**2. Navigate to the project directory**

```bash
cd WiFi-Manager-CLI
```

**3. Run the program**

```bash
python wifi_manager.py
```

## Build as a Windows EXE

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the executable:

```bash
pyinstaller --onefile --console --name "WiFi Manager" wifi_manager.py
```

Your executable will be available at:

```text
dist/WiFi Manager.exe
```

You can run it without installing Python on the target Windows computer.

## Project Structure

```text
WiFi-Manager-CLI/
│
├── wifi_manager.py
│
├── build/
├── dist/
│   └── WiFi Manager.exe
│
└── WiFi Manager.spec
```

## How It Works

This project uses the Windows `netsh wlan` command to interact with locally saved Wi-Fi profiles.

- `netsh wlan show profiles` – Lists saved Wi-Fi profiles.
- `netsh wlan show profile name="WIFI_NAME" key=clear` – Displays available profile details, including the stored security key when accessible.

## Disclaimer

This tool is intended for personal use and authorized systems only.

- Only access Wi-Fi credentials you are authorized to view.
- Password retrieval depends on Windows permissions and credential availability.
- This tool does not crack Wi-Fi passwords or access unsaved network credentials.

## Technologies Used

- Python
- Subprocess
- Regular Expressions
- Windows Netsh
- PyInstaller

## Contributing

Contributions, suggestions, and bug reports are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

**Made with Python 🐍**
