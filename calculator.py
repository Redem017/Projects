print("          Вы открыли Калькулятор систем счисления        ")
print() 
print("Список систем счисления c основанием:")
print("1(унарная): IIIIIIIII (0-10)")
print("2(бинарная): 01")
print("4(четверичная): 0123")
print("8(восьмеричная): 01234567")
print("9(девятичная): 012345678")
print("10(десятичная): 012345679")
print("12(двенадцатеричная): 0123456789AB")
print("16(шестнадцатеричная): 0123456789ABCDEF")
print("36(тридцатишестиричная): 0-Z")
print()
print("!Если вводите буквенное значение - вводите  c БОЛЬШОЙ БУКВЫ!")
print()

def foolproof():
 global a
 global b
 h = "".join(list(str(i) for i in range(10)))
 k = h + "".join([chr(ord("A")+i) for i in range(26)])
 a = input("Введите число: ")
 c = ["1", "2", "4", "8", "9", "10", "12", "16", "36"]
 if a == "в":
  print("Спасибо за пользование приложением")
  return
 while a.isdigit() == False and "I" not in a and a.isupper() == False:
  print("Неправильно. Попробуй еще раз ':-- ' ")
  a = input("Введите число: ")
  if a == "в":
   print("Спасибо за пользование приложением")
   return
   break
 b = input("В какую систему счисления нужно перевести?(введите значение из списка) ")
 print()
 if b == "в":
  print("Спасибо за пользование приложением")
  return
 while b.isalpha() == True:
  print("Неправильно. Попробуй еще раз :>)")
  b = input("Введите систему счисления, указанную в списке: ")
  if b == "в":
   print("Спасибо за пользование приложением")
   return
 while b not in c:
  print("Неправильно. Попробуй еще раз :-)")
  b = input("Введите систему счисления, указанную в списке: ")
  if b == "в":
   print("Спасибо за пользование приложением")
   return
foolproof() 

def tns():
 if a == "в":
  return
 if b == "в":
  return
  
 if b == "36" or b == "16" or b == "12":
  h = "".join(list(str(i) for i in range(10)))
  k = h + "".join([chr(ord("A")+i) for i in range(26)])
  g, dig = str(), str()
  a_36, b_36 = int(a), int(b)
  v = str()
  if a_36 < b_36:
    print(k[int(a_36)])
  if a_36 == b_36:
   print(10)
  if a_36 > b_36:
   while a_36 > b_36:
    digit = a_36 % b_36
    a_36 //= b_36
    dig += k[digit]
    if a_36  < b_36:
     g = k[a_36]
   v = g + dig[::-1]
   print(v)
   
 if b == "1":
  for i in range(int(a)):
   c = "I"
   print(c, end="")
 if b != "1" and b != "16" and b != "36" and b != "10" and b != "12":
  g = int(a)
  v = str()
  while g != 0:
   c = g % int(b)
   v += str(c)
   g = g // int(b)
  if int(b) < 10:
   print(v[::-1])
  if int(b) >= 10:
   print(v)
 if b == "10":
  h = "".join(list(str(i) for i in range(10)))
  k = h + "".join([chr(ord("A")+i) for i in range(26)])
  a_10, b_10 = a, b
#  if a_10.isalpha() == True:
#   print(len(a_10))
  if a_10.isdigit() == True:
   g_10 = int(a[::-1])
   cv = int(max(a_10))+1
   c_10 = 0
   v_10 = len(a_10) - 1
   while g_10 != 0:
    digit = g_10 % 10
    c_10 += digit * (cv**v_10)
    v_10 -= 1
    g_10 //= 10
   print(c_10)
  elif a_10.isalnum() == True:
   c_36 = list()
   v_36 = 0
   for alpha in a_10:
    if alpha.isdigit() == True:
     c_36.append(int(alpha))
    if alpha.isalpha() == True:
     c_36.append((k.find(alpha)))  
   g_36, el = max(c_36)+1, len(c_36)-1
   if 16 < g_36 < 36:
    g_36 = 36
   if g_36 < 16:
    g_36 = 12
   for i in range(len(c_36)):
    v_36 += c_36[i] * (g_36**el)
    el -= 1
   print(v_36)
   
tns()

def agn():
 print()
 print("Хотите ли Вы продолжить? ")
agn()

again = input("Введите да - если хотите продолжить и нет  - если желаете закончить ")

while again == "да":
 foolproof()
 tns()
 agn()
 again = input("Введите 'да' - если хотите продолжить и 'нет' - если желаете закончить ")

print("Спасибо за использование калькулятора")