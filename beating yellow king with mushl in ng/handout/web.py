from web3 import Web3

# 1. Kết nối đến mạng Sepolia (Dùng RPC public)
rpc_url = "https://rpc.sepolia.org"
w3 = Web3(Web3.HTTPProvider(rpc_url))

# Kiểm tra kết nối
if not w3.is_connected():
    print("Không thể kết nối đến Sepolia. Hãy thử đổi RPC URL.")
    exit()

# 2. Địa chỉ contract của challenge
target_address = "0x1d7E03675b15a6602A14Ff6321A2cc2ea16CF53C"

print(f"Đang đọc storage từ contract {target_address}...\n")

# 3. Duyệt qua các slot lưu trữ (Storage Slots)
# Biến private thường nằm ở slot 0 hoặc 1.
for i in range(3):
    # Lấy dữ liệu thô (hex)
    raw_data = w3.eth.get_storage_at(target_address, i)
    print(f"[Slot {i}] Hex: {raw_data.hex()}")

    try:
        # Cố gắng decode sang text
        # .strip(b'\x00') để loại bỏ các ký tự rỗng thừa
        text_data = raw_data.decode("utf-8", errors="ignore").strip('\x00')
        print(f"         Text: {text_data}")
    except Exception as e:
        print(f"         Không thể decode text.")
    print("-" * 30)