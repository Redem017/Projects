# Шифр Цезаря 

print("Добро пожаловать в 'Шивровальщик Цезаря'")
print()
print("Вы можете зашифровать и дешифровать любой текст, введенный Вами. Количество слов и предложений не ограничено.")
print()
print("Шифрование проводится сдвигом значения вправо, дешиврование - влево.")
print()
print("Для дешиврования, нужно указать ключ сдвига, если не знаете ключ сдвига - методом перебора значений сдвига: 32 - для русского языка, 25 - для английского(также в левую сторону).")
print()
print("В любой момент, Вы можете закончить сессию - просто введите три нуля: 000 .")
print()
print("Удачи!")
print()

def cezar():
 enc = input("Введите 1 - если нужно зашифровать, 0 - если дешифровать: ")
 if enc != "1" or enc != "0":
  while enc != "1":
   if enc == "0":
    break
   if enc == "000":
    return "Буду рад помочь :)"
    break
   enc = input("Введите 1 - если нужно зашифровать, 0 - если дешифровать: ")
  
 k = input("Введите частоту(номер) сдвига:ROT ")
 while k.isdigit() == False:
  k = input("Введите частоту(номер) сдвига:ROT ")
  if k == "000":
   return "Буду рад помочь :)"
   break
 ru = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
 en = "abcdefghijklmnopqrstuvwxyz"
 
 word = input("Введите текст: ")
 if word == "000":
  return "Буду рад помочь :)"
  
 for alpha in word:
     
  k = int(k)
  enc = int(enc)
  
  if alpha.islower() == True:
   ru = ru.lower()
   en = en.lower()
  if alpha.isupper() == True:
   ru = ru.upper()
   en = en.upper()
   
  v, c, n, g = str(), str(), str(), str()
  
  if enc == 1 and alpha in ru:
   y = (ru.index(alpha) + k) % len(ru)
   v += ru[y]
  if alpha.isalpha() == False:
   v += alpha
  if enc == 1:
   print(v, end="")
   
  if enc == 0 and alpha in ru:
   x = (ru.index(alpha) - k) % len(ru)
   c += ru[x]
  if alpha.isalpha() == False:
   c += alpha
  if enc == 0:
   print(c, end="")
   
  if enc == 1 and alpha in en:
   y_1 = (en.index(alpha) + k) % len(en)
   n += en[y_1]
# if alpha.isalpha() == False:
# n += a
  if enc == 1:
   print(n, end="")
   
  if enc == 0 and alpha in en:
   x = (en.index(alpha) - k) % len(en)
   g += en[x]
# if alpha.isalpha() == False:
# g += alpha
  if enc == 0:
   print(g, end="")
  
cezar()
print()
again = input("Хотите попробовать еще раз? Введите 'да' или 'нет' ")
while again != "нет":
 if again == "000":
  print("Рад был помочь :]")
  break
 cezar()
 print()
 again = input("Хотите попробовать еще раз? Введите 'да' или 'нет' ") 
print()
print("Спасибо за пользование приложением")