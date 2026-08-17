str = "khushmeet kaur saluja"
freq = {}

for ch in str:
    freq[ch] = freq.get(ch, 0) + 1

for ch in str:
    if freq[ch] == 1:
        print(ch)
        break
else:
    print(-1)