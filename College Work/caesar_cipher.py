def encrypt(text, key):
    result = ""
    for char in text:
        # FIX 1: chr() instead of char()
        shifted_char = chr((ord(char) - 65 + key) % 26 + 65)
        result += shifted_char 
    return result 

def decrypt(text, key):
    return encrypt(text, -key) 

def crack(text): 
    for key in range(1, 26):
        print(f"Key {key}: {decrypt(text, key)}")

def main():
    # FIX 2: Define current_key before the loop so it doesn't crash
    current_key = 0 
    
    while True:
        try:
            print("\n--- Caesar Cipher Menu ---")
            print("1. Input key")
            print("2. Encrypt message")
            print("3. Decrypt message")
            print("4. Crack a message")
            print("5. Exit") 

            choice = int(input("\nEnter your choice: ")) 

            if choice == 1:
                current_key = int(input("Enter a key: "))
                print(f"Current key set to {current_key}") 

            elif choice == 2:
                message = input("Enter message to encrypt: ")
                print(f"Ciphertext: {encrypt(message, current_key)}") 

            elif choice == 3:
                message = input("Enter message to decrypt: ") 
                print(f"Plaintext: {decrypt(message, current_key)}") 

            elif choice == 4:
                message = input("Enter message to crack: ") 
                crack(message) 

            elif choice == 5:
                print("Exiting Program") 
                break 

            else:
                print("Please choose from the above options!")
                continue 

        except ValueError:
            print("Please enter a number") 

if __name__ == "__main__":
    main()