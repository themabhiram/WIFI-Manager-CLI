
import subprocess
import re
import sys


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            shell=False
        )
        return result.stdout
    except Exception as e:
        print(f"\n[ERROR] {e}")
        return ""


def get_saved_wifi():
    output = run_command(
        ["netsh", "wlan", "show", "profiles"]
    )

    profiles = re.findall(
        r"All User Profile\s*:\s*(.+)",
        output
    )

    # Support Windows output localized in some languages
    if not profiles:
        profiles = re.findall(
            r"User Profile\s*:\s*(.+)",
            output
        )

    return [p.strip() for p in profiles]


def show_all_wifi():
    profiles = get_saved_wifi()

    print("\n========== SAVED WI-FI NETWORKS ==========")

    if not profiles:
        print("No saved Wi-Fi profiles found.")
        return

    for index, wifi in enumerate(profiles, start=1):
        print(f"[{index}] {wifi}")

    print(f"\nTotal saved networks: {len(profiles)}")


def show_wifi_passwords():
    profiles = get_saved_wifi()

    print("\n========== SAVED WI-FI PASSWORDS ==========")

    if not profiles:
        print("No saved Wi-Fi profiles found.")
        return

    for wifi in profiles:
        output = run_command([
            "netsh",
            "wlan",
            "show",
            "profile",
            f"name={wifi}",
            "key=clear"
        ])

        match = re.search(
            r"Key Content\s*:\s*(.*)",
            output
        )

        password = match.group(1).strip() if match else None

        print(f"\nWi-Fi Name : {wifi}")

        if password:
            print(f"Password  : {password}")
        else:
            print("Password  : Not available (open network, "
                  "not stored, or insufficient permissions)")


def main():
    while True:
        print("\n")
        print("=" * 42)
        print("           WIFI MANAGER CLI")
        print("=" * 42)

        print("\n[1] Show All Saved Wi-Fis")
        print("[2] Show Saved Wi-Fi Passwords")
        print("[3] Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            show_all_wifi()

        elif choice == "2":
            show_wifi_passwords()

        elif choice == "3":
            print("\nExiting Wi-Fi Manager. Goodbye!")
            sys.exit(0)

        else:
            print("\n[!] Invalid option. Please try again.")


if __name__ == "__main__":
    main()
