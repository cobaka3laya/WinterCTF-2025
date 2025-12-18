flag = 'RTK{fake_flag}'
key = 15

def encrypt_flag(flag, key):
    ciphertext = ''
    for i in range(len(flag)):
        ciphertext += chr(ord(flag[i]) ^ key)
    return ciphertext
    
encrypted_flag = encrypt_flag(flag, key)
print(f"Here you go: {encrypted_flag}")

# encrypted: ][Dt[g;{Px;|P<;:VP_VCYC>r