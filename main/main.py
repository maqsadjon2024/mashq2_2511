# 2-misol
sentence = input("Jumla kiriting: ")

words = sentence.split()
secret = ""

for w in words:
    secret += w[0]

print(secret)
