from random import randint

def get_flag():
    bytearr = (121856, 115712, 112640, 129024, 121856, 55296, 117760, 55296, 121856, 120832, 55296, 92160, 120832, 54272, 101376, 51200, 116736, 50176, 121856, 55296, 92160, 115712, 50176, 120832, 112640, 36864, 36864, 36864, 122880)
    return "".join(map(lambda i: chr((i//1024)^5), bytearr))

def get_key():
    key = [randint(1, 1024) for num in range(8)]
    return "-".join(map(str, key))

def main():
    password = input("Welcome to the ViPNet Blue Edition installer.\nEnter your license key to continue the installation: ")
    if password == get_key():
        print(f"The key is correct. Your flag: {get_flag()}")
    else:
        print("The key is wrong! :(")

    input("Press Enter to exit...")

if __name__ == "__main__":
    main()