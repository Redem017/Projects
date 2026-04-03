# числовая угадайка

from random import*

#lis = randint(1, 100)

print("Добро пожаловать в числовую угадайку")
print()

def greeting():
 global a
 global b
 print("Введите диапозон чисел в котором Вы хотите отгадывать числа. Диапозон вводится от a до b(включительно)")
 print("a = ", end="")
 a = int(input())
 print("b = ", end="")
 b = int(input())
 
greeting()
print()

def is_valid():
 print(f"Введите число от {a} до {b}: ", end="")
 g = input()
 print()
 flag = False
 while flag == False:
  if g.isdigit() and a <= int(g) <= b:
   flag = True
   break
  print(f"Введите число от {a} до {b}: ", end="")
  g = input()
  print()
 g = int(g)
 return g
   
print()

def play_game():
 lis = randint(a, b)
 v = is_valid()
 cnt = 1
 g = 0
 while v != lis: 
  if a > v or v > b:
   print("Вы вышли из диапозона")
   break
  if v > lis:
   print("Ваше число больше загаданного попробуйте еще разок")
  if v <lis:
   print("Ваше число меньше загаданного, попробуйте еще разок")
  print(f"Введите число число от {a} до {b}:", end="")
  v = input()
  if v.isdigit() == True:
   v = int(v)
   cnt += 1
  else:
   print("Это не числовое значение")
   break
  print()
 if v == lis:
  print("Вы угадали, поздравляем!")
  print("Количество попыток:", cnt)
  
 
play_game()
 
print("Хотите попробовать еще раз? Введите 'Да' - если хотите, 'Нет' - если не хотите")

again = input()
#if again == "да":
# greeting()
while again.lower() == "да":
 greeting()
# is_valid()
 play_game()
 print("Хотите попробовать еще раз? Введите 'Да' - если хотите, 'Нет' - если не хотите")
 again = input()
print("Спасибо, что играли в числовую угадайку. Еще увидимся...")