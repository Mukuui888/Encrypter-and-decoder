#for Encoding and Decoding 

#process step : 1.plain text / 2. Key (Shift Number)

alphabet = [chr(i) for i in range(97, 123)]

def ceaser(text, shift_amount, direction):
    final_text = ""
    if direction == "decode":
        shift_amount *= -1
    for char in text:  
        if char in alphabet:
            position = alphabet.index(char)
            new_position = (position + shift_amount) % 26  
            final_text += alphabet[new_position]
        else:
            final_text += char
    print(f"{direction}d message is {final_text}")

is_end = False
while not is_end:
    direction = input("Choose encode or decode : ").lower()
    message = input("Enter the message : ").lower()
    shift = int(input("Enter the shift number : "))
    
    ceaser(text=message, shift_amount=shift, direction=direction)  
    
    restart = input("Do u wanna continue? Yes or No: ").lower()
    if restart == "no":
        is_end = True
        print("Thanks for using my Program!")

    


    
    
    
                
                
            
            



    
    

