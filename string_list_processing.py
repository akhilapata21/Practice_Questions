
strings = ["Csk", "hello world", "python", "lion"]
sorted_by_length = sorted(strings, key=len)
palindromes = [s for s in strings if s == s[::-1]]
hyphenated = [s.replace(" ", "-") for s in strings]

print("Sorted:", sorted_by_length)
print("Palindromes:", palindromes)
print("Hyphenated:", hyphenated)