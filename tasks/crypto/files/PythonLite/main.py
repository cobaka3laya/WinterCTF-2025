import string

flag = open('flag.txt')
msg = flag.read()

def encryption(msg):
    
    contr = []
    
    for char in msg:
        contr.append((123 * ord(char) + 18) % 256)
    return bytes(contr)

contr = encryption(msg)

encrypt = open('file.enc','w')
encrypt.write(contr.hex())

encrypt.close()
