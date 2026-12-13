s = "abciiidef"
k = 3

vowels = "aeiou"
vowel_count = 0

for i in range(k):
    if s[i] in vowels:
        vowel_count += 1

max_vowels = vowel_count

for i in range(k, len(s)):
    if s[i - k] in vowels:
        vowel_count -= 1

    if s[i] in vowels:
        vowel_count += 1

    max_vowels = max(vowel_count, max_vowels)

print(max_vowels)
