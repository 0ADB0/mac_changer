import subprocess
import sys
import re # Regular Expressions, to find the MAC in text

def get_current_mac(interface_name):
    """
    Finds and returns the current MAC address for a given interface.
    """
    print(f"[+] Getting current MAC for interface: {interface_name}")
    try:
        # 1. Run the 'ipconfig /all' command
        # 'capture_output=True' saves the command's text output
        # 'text=True' decodes the output as text (not bytes)
        output = subprocess.run(["ipconfig", "/all"], capture_output=True, text=True, check=True)
        
        # 2. Use 'regex' to find the MAC address in the massive output
        # This regex looks for "Physical Address. . . . . . . . : XX-XX-XX-XX-XX-XX"
        mac_search = re.search(r"(\w\w-\w\w-\w\w-\w\w-\w\w-\w\w)", output.stdout)
        
        if mac_search:
            return mac_search.group(0) # Return the found MAC (e.g., "00-1A-2B-...")
        else:
            print(f"[ERROR] Could not find a MAC address for interface '{interface_name}' in 'ipconfig' output.")
            return None
            
    except subprocess.CalledProcessError:
        print("[ERROR] 'ipconfig /all' command failed. Are you running as Administrator?")
        return None
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred: {e}")
        return None

def change_mac(interface_name, new_mac):
    """
    Changes the MAC address for a given interface using 'netsh' command.
    """
    print(f"\n[+] Changing MAC address for '{interface_name}' to {new_mac}...")
    
    try:
        # 1. Disable the network adapter
        print("  [INFO] Disabling the network adapter...")
        subprocess.run(["netsh", "interface", "set", "interface", interface_name, "admin=disable"], check=True)
        
        # 2. Change the MAC address
        # This command is very specific to Windows
        print(f"  [INFO] Setting new MAC: {new_mac}...")
        reg_key = f"SYSTEM\\CurrentControlSet\\Control\\Class\\{{4d36e972-e325-11ce-bfc1-08002be10318}}\\0001" # This key is usually correct
        subprocess.run(["reg", "add", f"HKEY_LOCAL_MACHINE\\{reg_key}", "/v", "NetworkAddress", "/d", new_mac, "/f"], check=True)
        
        # 3. Re-enable the network adapter
        print("  [INFO] Enabling the network adapter...")
        subprocess.run(["netsh", "interface", "set", "interface", interface_name, "admin=enable"], check=True)
        
        print(f"\n[SUCCESS] MAC Address for '{interface_name}' should now be changed.")
        
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] A command failed to execute. Are you running this script as ADMINISTRATOR?")
        print(f"  Command that failed: {e.cmd}")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")

# --- Main Program Execution ---
if __name__ == "__main__":
    
    print("--- Windows MAC Address Changer ---")
    print(" [!] This script MUST be run with Administrator privileges.\n")
    
    # --- HOW TO FIND YOUR 'interface_name' ---
    # 1. Open CMD
    # 2. Type: ipconfig /all
    # 3. Look for your main connection (e.g., "Ethernet adapter Ethernet" or "Wi-Fi adapter Wi-Fi")
    # 4. The 'Description' line is NOT the name. The name is the title of the section.
    
    try:
        iface = input("Enter the Interface Name (e.g., 'Ethernet' or 'Wi-Fi'): ").strip()
        new_mac_addr = input("Enter the new MAC address (e.g., 001122334455): ").strip()
        
        if not iface or not new_mac_addr:
            print("[ERROR] Interface name and new MAC address are required.")
            sys.exit(1)
            
        if len(new_mac_addr) != 12:
            print("[ERROR] New MAC address must be 12 characters long (e.g., 001122334455).")
            sys.exit(1)
            
        # 1. Get current MAC
        current_mac = get_current_mac(iface)
        if current_mac:
            print(f"[INFO] Current MAC is: {current_mac}")
        
        # 2. Change the MAC
        change_mac(iface, new_mac_addr)
        
        # 3. Verify the change
        print("\n[+] Verifying the change...")
        new_mac_check = get_current_mac(iface)
        if new_mac_check and new_mac_check.replace('-', '').lower() == new_mac_addr.lower():
            print(f"[SUCCESS] Verification successful! New MAC is: {new_mac_check}")
        else:
            print(f"[WARNING] MAC address change could not be verified.")
            print(f"  'ipconfig' still shows: {new_mac_check}")

            
    except KeyboardInterrupt:
        print("\n[!] User interrupted. Exiting.")
    except Exception as e:
        print(f"\n[ERROR] Main loop error: {e}")