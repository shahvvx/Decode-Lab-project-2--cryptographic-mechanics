import string

def caesar_cipher_engine(text, shift, mode='encrypt'):
    """
    Core engine for basic encryption and decryption using Caesar Cipher logic.
    
    Parameters:
        text (str): The input string to process.
        shift (int): The numerical shift key.
        mode (str): Operation mode, either 'encrypt' or 'decrypt'.
        
    Returns:
        str: The resulting ciphertext or plaintext.
    """
    result = ""
    
    # Decryption is the inverse operation of encryption
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        # Process Uppercase Letters
        if char.isupper():
            # Step 1: ord(char) -> ASCII Conversion
            # Step 2: Subtract 65 (Base) to get position 0-25
            # Step 3: Add shift and apply % 26 (Modular Arithmetic)
            # Step 4: Add 65 (Base) and convert back with chr()
            result += chr((ord(char) - 65 + shift) % 26 + 65)
            
        # Process Lowercase Letters
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
            
        # Handle Non-alphabetic Characters (Spaces, Numbers, Punctuation)
        else:
            result += char
            
    return result


if __name__ == "__main__":
    print("--- DecodeLabs Cryptographic Engine ---")
    raw_data = "Hello DecodeLabs 2026!"
    key = 3

    # Encrypting Data
    encrypted_data = caesar_cipher_engine(raw_data, key, mode='encrypt')
    print(f"Ciphertext:          {encrypted_data}")

    # Decrypting Data (Validation)
    decrypted_data = caesar_cipher_engine(encrypted_data, key, mode='decrypt')
    print(f"Decrypted Plaintext: {decrypted_data}")