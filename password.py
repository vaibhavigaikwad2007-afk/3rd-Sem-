import random
import string

def generate_password(length):                    # The function's job is to generate and return a password 
    lengths = string.ascii_letters                # abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNYZ 
    digits = string.digits                        # 0123456789
    symbol = string.punctuation                   # !#$%&'()*+,-./:;<=>?@[\]^_

    all_char = lengths + digits + symbol          # created one string We need this list because we will keep adding random characters to it.

    password = []                                  
    for i in range(length):                       # created loop if length 5 so 5 time random choose happen
        password.append(random.choice(all_char))  # This chooses one random character from all_char
                                                  # random.choice(all_char)
    random.shuffle(password)                      #                 ↓
                                                  #                 @                      
    return''.join(password)                       # Convert LIST → STRING password = ['K', '@', '2', 'a', '7'] But we want:K@2a7 so

length = int(input("enter password length:"))
pws = generate_password(length)
print(f"Generated Password : {pws}")
print("Password strength : Strong")