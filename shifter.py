def shift(shifter,text):
    result=""
    for char in text:
        if char.isalpha():
            shift_amount = shifter % 26
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + shift_amount) % 26 + base)
            result += new_char
        else:
            result += char
    return result

text= input("Enter text to shift: ")
num=int(input("Enter shift amount: "))
print(shift(num,text))