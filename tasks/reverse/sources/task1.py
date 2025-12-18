message = "72746b7b70797468306e5f643363306d70696c335f7434736b7d"
flag = input("Enter flag: ")
if flag == bytes.fromhex(message).decode('utf-8'):
    print("Correct flag!")
else:
    print("Incorrect flag!")

input("Press Enter to exit...")