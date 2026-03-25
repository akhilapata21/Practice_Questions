

sentence = input("Enter a sentence: ")

vowels = "aeiouAEIOU"
v_count = sum(1 for ch in sentence if ch in vowels)
c_count = sum(1 for ch in sentence if ch.isalpha() and ch not in vowels)

print("Vowels:", v_count)
print("Consonants:", c_count)
print("Reversed:", sentence[::-1])
print("Spaces replaced:", sentence.replace(" ", "_"))
print("Capitalized words:", sentence.title())