bytearr = [114, 116, 107, 123, 115, 116, 52, 114, 116, 95, 114, 51, 118, 51, 114, 115, 51, 95, 116, 52, 115, 107, 125]
password = input("Enter password: ")
if password == "Sup3rP@ssw0rd":
    print(f"Correct! Your flag: {"".join(map(chr, bytearr))}")
else:
    print("Incorrect password!")

input("Press Enter to exit...")