word = []

while 1:
    s = input(f"Введите слово или stop для завершения ввода: ")
    if s.upper() == "STOP":
        break
    word.append(s)

st = " ".join(word)
print("Ваши слова:",st)
