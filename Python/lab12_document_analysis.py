sentence = input("Enter a sentence: ")

words = len(sentence.split())
vowels = consonants = digits = spaces = special = 0

for ch in sentence:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

letters = vowels + consonants
percentage = (vowels / letters * 100) if letters else 0

print("=" * 40)
print("DOCUMENT ANALYSIS REPORT")
print("=" * 40)

print("Sentence:", sentence)
print("Total characters:", len(sentence))

print("\n--- Character Breakdown ---")
print("Words:", words)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)

print("\n--- Summary ---")
print("Total letters:", letters)
print(f"Vowel percentage: {percentage:.1f}%")

print("=" * 40)
print("Analysis Complete!")
print("=" * 40)