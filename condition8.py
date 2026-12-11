char = input("enter one character: ")
if char.lower() in "aeiou":
    print("vowel.")  
elif char.isalpha():
 print("consonant.")
elif char.isdigit():
    print("digit.")
else:
     print("special character.")