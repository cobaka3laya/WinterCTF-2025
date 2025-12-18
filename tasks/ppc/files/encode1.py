import random
import base64

def encrypt_flag(flag, key):
  encrypted_flag = ''
  key_length = len(key)
  random_shift = random.randint(1, 25)
  for i, char in enumerate(flag):
    shift = (ord(key[i % key_length]) + random_shift) % 26
    encrypted_char = chr((ord(char) + shift) ^ ord(key[i % key_length]))
    encrypted_flag += encrypted_char
  return base64.b64encode(bytes(encrypted_flag, 'utf-8')), random_shift

def generate_key(length=32):
  alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
  return ''.join(random.choice(alphabet) for _ in range(length))
  
flag = "RTK{fake_flag}"
key = generate_key()
encrypted_flag, random_shift = encrypt_flag(flag, key)
print(f"Random shift: {random_shift}")
print(f"Your Key: {key}")
print(f"Your flag: {encrypted_flag}")

# Random shift: 5
# Your Key: TYFH48zftnwkoHsAwmF9za0hUVogTtEb
# Your flag: b'CT0kw5xtSTJeBBrDsAwVAcO3MA0Sw4NBw6oWYTYNNTdQw5w='