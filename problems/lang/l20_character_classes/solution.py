s = input()
letters = sum(1 for c in s if c.isalpha())
digits = sum(1 for c in s if c.isdigit())
spaces = s.count(" ")
other = len(s) - letters - digits - spaces
print("letters", letters, "digits", digits, "spaces", spaces, "other", other)
print(s.upper())
