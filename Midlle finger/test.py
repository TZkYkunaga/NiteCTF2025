import numpy as np

# 1. Load dữ liệu
try:
    trace = np.load('middle_fingers_trace.npy')
except FileNotFoundError:
    # Nếu chạy trong folder con
    import os
    trace = np.load(os.path.join(os.path.dirname(__file__), 'middle_fingers_trace.npy'))

samples_per_char = 1000
symbols_per_char = 4
samples_per_symbol = 250

def char_to_bit_pairs(char):
    val = ord(char)
    bits = f"{val:08b}"
    return [bits[i:i+2] for i in range(0, 8, 2)]

known_text = "nite"
print(f"{'Char':<5} {'Bits':<6} {'STD (Power)':<15} {'MAX Value':<15} {'MIN Value'}")
print("-" * 65)

metrics = []

for i, char in enumerate(known_text):
    char_trace = trace[i*samples_per_char : (i+1)*samples_per_char]
    expected_pairs = char_to_bit_pairs(char)
    
    for j in range(symbols_per_char):
        symbol_trace = char_trace[j*samples_per_symbol : (j+1)*samples_per_symbol]
        
        # Thử các chỉ số khác nhau
        val_std = np.std(symbol_trace)
        val_max = np.max(symbol_trace)
        val_min = np.min(symbol_trace)
        
        print(f"'{char}'   {expected_pairs[j]}      {val_std:.5f}        {val_max:.5f}        {val_min:.5f}")
        metrics.append({'bits': expected_pairs[j], 'std': val_std})

print("-" * 65)