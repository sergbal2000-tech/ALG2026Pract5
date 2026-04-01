k = int(input("Введите кол слов: "))
word = []

for i in range(0,k):
    s = input(f"Введите слово №{i+1}: ")
    word.append(s)

st = " ".join(word)
print("Ваши слова:",st)
