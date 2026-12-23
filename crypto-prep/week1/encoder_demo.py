import base64

# 1. 输入一段文字（str）
text = input("请输入一段中文或英文：")

# 2. str -> bytes（UTF-8 编码）
raw_bytes = text.encode("utf-8")
print(f"\n[UTF-8 字节] 长度={len(raw_bytes)} 字节 | 内容={raw_bytes}")

# 3. bytes -> hex 字符串
hex_str = raw_bytes.hex()
print(f"[Hex 十六进制] 长度={len(hex_str)} 字符 | 内容={hex_str}")

# 4. bytes -> Base64 字符串（注意 b64encode 返回的是 bytes，需再 decode 成 str 方便展示）
b64_str = base64.b64encode(raw_bytes).decode("ascii")
print(f"[Base64 编码] 长度={len(b64_str)} 字符 | 内容={b64_str}")

# 5. 反向还原验证：hex -> bytes -> str，Base64 -> bytes -> str
from_hex = bytes.fromhex(hex_str).decode("utf-8")
from_b64 = base64.b64decode(b64_str).decode("utf-8")

print(f"\n[从 Hex 还原]    {from_hex}")
print(f"[从 Base64 还原] {from_b64}")