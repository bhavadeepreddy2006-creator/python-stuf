from collections import Counter
def distinct_vowel_collector(s):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    # Collect vowels only
    vowel_list = [ch for ch in s if ch in vowels]
    # Frequency count
    freq = Counter(vowel_list)
    # Distinct vowels
    distinct = set(vowel_list)
    # Output
    print(len(distinct))
    for ch in sorted(freq):
        print(ch, freq[ch])
# Driver Code
T = int(input())
for _ in range(T):
    s = input().strip()
    distinct_vowel_collector(s)
    print()
