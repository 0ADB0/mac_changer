# Project 16: Windows MAC Address Changer

## Description

This script is a Python tool for changing the MAC (Media Access Control) address of a network interface on a **Windows** operating system. A MAC address is a unique "digital fingerprint" or "physical address" for your network card (like `00-1A-2B-...`).

This is a fundamental tool for **Operational Security (OpSec)** and **Anonymity**. Before scanning a network or performing a penetration test, an operator may change their MAC address to avoid leaving their *real* hardware fingerprint in the target's logs.

This project's technical core is the `subprocess` module, which allows Python to run and control external command-line applications (like `netsh.exe` and `reg.exe`).

**WARNING: This script requires ADMINISTRATOR privileges to run.**

## Features

* **Runs OS Commands:** Uses the `subprocess` library, the modern standard for executing system commands from Python (safer than the old `os.system`).
* **Regex Parsing:** Uses the `re` (Regular Expressions) module to parse the output of `ipconfig /all` to find the *current* MAC address.
* **Safe State Management:** Properly disables the network interface (`netsh ... admin=disable`) before making changes and re-enables it (`netsh ... admin=enable`) afterward.
* **Registry Modification:** Uses the `reg` command to write the new MAC address directly to the Windows Registry, which is the correct procedure for Windows.
* **Verification:** Automatically runs `ipconfig /all` *after* the change to verify that the new MAC address has been successfully applied.

## How to Use

1.  **Prerequisites:** This script uses only built-in Python libraries (`subprocess`, `sys`, `re`). No installation is required.

2.  **Find Your Interface Name:**
    * Open `cmd.exe`.
    * Type `ipconfig /all`.
    * Look for the title of the section for your main connection (e.g., `Ethernet adapter Ethernet:` or `Wireless LAN adapter Wi-Fi:`). The name is the part *after* the description (e.g., `Ethernet` or `Wi-Fi`).

3.  **Run as Administrator:**
    * You **must** run this script from a `cmd` or `PowerShell` that was "Run as Administrator".
    * Navigate to the script directory: `cd C:\path\to\your\script`
    * Run the script: `python mac_changer.py`

4.  **Enter Credentials:**
    * **Interface Name:** The name you found in Step 2 (e.g., `Wi-Fi`).
    * **New MAC Address:** A 12-digit hex string *without* dashes (e.g., `001122334455`).

## How to Revert to Your Original MAC Address

This script makes a persistent change. To revert to your factory-default MAC:
1.  Open **Device Manager**.
2.  Expand **Network adapters**.
3.  Right-click your adapter (e.g., "Intel(R) Wi-Fi 6...") -> **Properties**.
4.  Go to the **Advanced** tab.
5.  In the *Property* list, find **Network Address** (or "Locally Administered Address").
6.  The *Value* will show your fake MAC (`001122334455`). Select the **"Not Present"** (or "Yok") checkbox instead.
7.  Click **OK**. Your adapter will reset, and your original, permanent MAC address will be restored.