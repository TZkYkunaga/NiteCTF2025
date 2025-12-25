import math

# Giá trị C từ server
c = 686353534347048919767178284239725854949441278014351860385958585590913798408042635384904266454478870983210588967859244574804571994775887751861568568353007688741382356347552505131593088244069854319238635484260671567380876124724711656966813588412924104552683834303028036635646009898060157208110816343069366771

# 1. Tính căn bậc 2
m = math.isqrt(c)

# 2. Chuyển sang bytes
# Chúng ta dùng byteorder='big' (chuẩn thường dùng trong crypto)
flag_bytes = m.to_bytes((m.bit_length() + 7) // 8, byteorder='big')

# 3. In ra dạng bytes thô (có chữ b'...') để tìm flag
print("Raw bytes:", flag_bytes)

# Nếu muốn lọc sạch chỉ lấy phần text có thể đọc được:
try:
    # ignore errors để bỏ qua các ký tự rác không đọc được
    print("Cleaned text:", flag_bytes.decode('utf-8', errors='ignore'))
except:
    pass