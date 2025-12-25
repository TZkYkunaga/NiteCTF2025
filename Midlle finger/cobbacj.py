from pwn import *
import hashpumpy
import binascii
import re

# --- CONFIGURATION ---
HOST = 'vegas.chals.nitectf25.live'
PORT = 1337
USERNAME = b'2' # Using the username from your logs

def get_clean_voucher(r):
    """Buys a lottery ticket to get a fresh, valid voucher."""
    print("[*] Playing Lottery to generate a base voucher...")
    r.recvuntil(b'Enter your choice:')
    r.sendline(b'3') # Lottery
    r.recvuntil(b'pay')
    r.sendline(b'1') # Pay $1
    
    output = r.recvuntil(b'Exit').decode()
    
    # Extract Voucher Data (Hex) and Voucher Code (Hash) using Regex
    # Pattern looks for: Voucher data:  327c38
    data_match = re.search(r'Voucher data:\s+([a-fA-F0-9]+)', output)
    # Pattern looks for: Voucher code:  fa5a...
    code_match = re.search(r'Voucher code:\s+([a-fA-F0-9]+)', output)
    
    if data_match and code_match:
        v_data_hex = data_match.group(1)
        v_code = code_match.group(1)
        print(f"[+] Got Base Voucher:\n    Data: {v_data_hex}\n    Sig:  {v_code}")
        return v_data_hex, v_code
    else:
        print("[-] Failed to find voucher in output.")
        print(output)
        return None, None

def solve():
    r = remote(HOST, PORT, ssl=True)
    
    # Login
    r.recvuntil(b'Enter your username:')
    r.sendline(USERNAME)
    
    # Step 1: Get a valid voucher
    original_data_hex, original_sig = get_clean_voucher(r)
    if not original_data_hex:
        return

    # Decode hex to raw bytes (e.g., "327c38" -> b"2|8")
    original_data = binascii.unhexlify(original_data_hex)
    
    # The payload we want to inject (Add 1 Billion)
    # Based on your logs, format is likely: User|Balance
    append_data = b"|1000000000" 

    print("[*] Starting Length Extension Attack Loop...")
    
    # Step 2: Brute-force the Secret Key Length (usually 8-32 bytes)
    for key_len in range(8, 65):
        # Generate new signature and data with padding
        new_sig, new_data = hashpumpy.hashpump(
            original_sig, 
            original_data, 
            append_data, 
            key_len
        )
        
        # Convert new_data back to Hex for the server
        new_data_hex = binascii.hexlify(new_data).decode()
        
        # Step 3: Try to Redeem
        # Note: We need a fresh connection loop or handle the menu carefully.
        # Since we are already in the menu loop:
        
        r.recvuntil(b'Enter your choice:')
        r.sendline(b'4') # Redeem Voucher
        
        # Server asks for CODE (Signature) then DATA (Hex)
        # Based on your log: "Enter voucher code(hex):"
        r.recvuntil(b'voucher code(hex):')
        r.sendline(new_sig.encode())
        
        # Then "Enter voucher data(hex):"
        r.recvuntil(b'voucher data(hex):')
        r.sendline(new_data_hex.encode())
        
        response = r.recvuntil(b'Exit').decode()
        
        # Check if successful
        if "Redeemed" in response or "Updated balance" in response:
             # Parse balance to be sure
            bal_match = re.search(r'Updated balance: \$(\d+)', response)
            if bal_match:
                balance = int(bal_match.group(1))
                print(f"\n[!!!] ATTACK SUCCESSFUL at Key Length {key_len}!")
                print(f"[+] Current Balance: ${balance}")
                
                if balance >= 1000000000:
                    print("[*] GETTING FLAG...")
                    r.sendline(b'6') # Get Flag
                    print("\n" + "="*50)
                    print(r.recvall().decode())
                    print("="*50)
                    return
            else:
                # Sometimes it says redeemed but logic failed, keep trying
                pass
        
        # If failed, we are likely broke (wallet lost) and need a new ticket?
        # Actually, usually in these challenges, the "Redeem" fails but you stay in menu.
        # However, sending bad data might crash the script flow or server requires valid format.
        print(f"[-] Key len {key_len} failed.", end='\r')

if __name__ == "__main__":
    solve()