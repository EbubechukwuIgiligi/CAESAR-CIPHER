
print(""",adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88          
                                                                  
           88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88                                             """)

alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

todo = input("type 'encode' to encrypt and 'decode' to decrypt: ").lower()
text = input("type your message: ").lower()
shift = int(input("how many times do you want to shift the letters? "))

def encrypt(original_text, shifted_amount):
    ciphered_text = ""
    for letters in original_text:
        if letters in alphabets:
            shifted_position = alphabets.index(letters) + shifted_amount
            shifted_position %= len(alphabets)
            ciphered_text += alphabets[shifted_position]
        else:
            ciphered_text += letters
    print(f"the encoded text is : {ciphered_text}.")

def decrypt(original_text, shifted_amount):
        deciphered_text = ("")
        for letters in original_text:
            if letters in alphabets:
                shifted_position = alphabets.index(letters) - shifted_amount
                shifted_position %= len(alphabets)
                deciphered_text += alphabets[shifted_position]
            else:
                deciphered_text += letters
        print(f"the decoded text is : {deciphered_text}")

def caesar(original_text, shifted_amount, direction):
    if direction == "encode":
        encrypt(original_text, shifted_amount)
    elif direction == "decode":
        decrypt(original_text, shifted_amount)
caesar(original_text = text, shifted_amount = shift, direction = todo)

restart = input("type 'yes' to restart the program and 'no' to end it: ")
if restart == "yes":
        todo = input("type 'encode' to encrypt and 'decode' to decrypt: ").lower()
        text = input("type your message: ").lower()
        shift = int(input("how many times do you want to shift the letters? "))

        caesar(original_text=text, shifted_amount=shift, direction=todo)

else:
    print("GOODBYE!")

