from pwn import *

# Kết nối server
r = remote('floating.chals.nitectf25.live', 1337, ssl=True)

# Bộ số bạn đã tìm ra (đã làm tròn khớp với input của bạn)
# Lưu ý: Thứ tự phải đúng từ Q1 đến Q15
payload = [
    155.984771, 138.660056, 59.611045, 65.934947, 15.593681,
    158.796518, 98.458057, 15.650545, 78.698366, 137.919610,
    30.682324, 30.959638, 22.125601, 274.923356, 92.096963
]

r.recvuntil(b"Answer these questions with EXACT precision...\n\n")

for i, val in enumerate(payload):
    r.recvuntil(b"? ")
    print(f"Sending Q{i+1}: {val}")
    r.sendline(str(val).encode())

print("\n>>> KẾT QUẢ TỪ SERVER:")
r.interactive()