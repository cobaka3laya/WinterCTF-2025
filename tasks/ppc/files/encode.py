import random
import base64

def generate_key(length=16):
  alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
  return ''.join(random.choice(alphabet) for _ in range(length))

def encrypt_flag(flag, key):
  encrypted_flag = ''
  for i in range(len(flag)):
    encrypted_flag += chr((ord(flag[i]) + ord(key[i % len(key)])) % 256)
  return base64.b64encode(bytes(encrypted_flag, 'utf-8'))

key = generate_key()
flag = "RTK{test_flag}"
encrypted_flag = encrypt_flag(flag, key)
print(f"Зашифрованный флаг: {encrypted_flag}")
print(f"Ключ: {key}")

# Зашифрованный флаг: b'wp7CosK3w6bDh8KtwqLDocOFwpbCpsKyfcOOwprDhsKAwpXDi8K7w4zCkcKPwrrCmMOi'
# Ключ: LNlksE9nfeqSIo4Z