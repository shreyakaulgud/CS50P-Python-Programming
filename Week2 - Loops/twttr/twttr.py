text = input("Input: ")

vowels = "AEIOUaeiou"
result = ""

for char in text:
    if char not in vowels:
        result += char

print("Output:", result)
