# Boss 2: Count Vowels
# Instructions:
# Write a function count_vowelsads(s) that takes a string and returns the number of vowels (a, e, i, o, u, both uppercase and lowercase) in it. The function should:
# Accept a string as input.
# Ignore case when counting vowels.
# Test Cases:
# assert count_vowels("hello") == 2 
# assert count_vowels("AEIOU") == 5 
# assert count_vowels("Python") == 1 
# assert count_vowels("bcd") == 0 
# assert count_vowels("The Quick Brown Fox") == 5

def count_vowels(s):
    count = 0
    vowels = "aeiou"

    for char in s.lower():
        if char in vowels:
            count += 1

    return count

text = input("Enter a sentence: ")

result = count_vowels(text)

print(result)
