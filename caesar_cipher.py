while True:
    
    print("\n" + "=" * 40)
    print("      CAESAR CIPHER ENCRYPTION TOOL")
    print("=" * 40)
    
    print("1. Encrypt Text")
    print("2. Decrypt Text")
    print("3. Exit")
    
    try:
        choice = int(input("Enter your choice(1-3): "))
    except ValueError:
        print("Choice must be a number 1, 2 or 3")
        continue
    
    if choice == 3:
        print("Thank you for using Caesar Cipher Tool...!")
        break 
    
    elif choice == 1:
        text = input("\nEnter the text to Encrypt:  ")
        
        try:
            shift = int(input("Enter a shift value: "))
        except ValueError:
            print("Shift value must be a number!!")
            continue
        
        encrypted_text = ""

        for ch in text:
            
            if ch.islower():
                ascii_value = ord(ch)
                shifted_ascii = (ascii_value - ord('a') + shift) % 26 + ord('a')
                encrypted_text += chr(shifted_ascii)
            elif ch.isupper():
                ascii_value = ord(ch)
                shifted_ascii = (ascii_value - ord('A') + shift) % 26 + ord('A')
                encrypted_text += chr(shifted_ascii)

            else:
                encrypted_text += ch
                    
        print("Encrypted Text: ", encrypted_text)
            
    elif choice == 2:
        text = input("\nEnter the Text to Decrypt: ")
        
        try:
            shift = int(input("Enter a shift value: "))
            
        except ValueError:
            print("Shift value must be a number!!")
            continue
        
        decrypted_text = ""
        
        for ch in text:
            
            if ch.islower():
                ascii_value = ord(ch)
                shifted_ascii = (ascii_value - ord('a') - shift) % 26 + ord('a')
                decrypted_text += chr(shifted_ascii)

            elif ch.isupper():
                ascii_value = ord(ch)
                shifted_ascii = (ascii_value - ord('A') - shift) % 26 + ord('A')
                decrypted_text += chr(shifted_ascii)

            else:

                decrypted_text += ch
                
        print("Decrypted Text: ", decrypted_text)
                
        
    else:
        print("Invalid Input, choose 1, 2 or 3")