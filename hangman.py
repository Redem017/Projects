#hangman

from random import *
def get_word():
 global f
 global word
 word = str()
 print("Прежде, чем мы начнем игру, предлагаю выбрать категорию")
 print()
 fruits = ["Яблоко", "Груша", "Арбуз", "Слива",
 "Манго", "Виноград", "Вишня", "Черешня",
 "Дыня", "Персик", "Инжир", "Малина",
 "Клубника", "Ежевика", "Земляника",
 "Мандарин", "Апельсин"]
 musician = ["Король и Шут", "Ария", "Слот",
 "AC DC","Нуки", "Rammstein",
 "System of Down", "Eminem",
 "Nirvana", "Многознал",
 "Gorillaz", "Виктор Цой", "Высоцкий", 
 "Stromae", "Akira Yamaoka"]
 city = [i for i in "Псков Анадырь Мелитополь Иловайск Омск Благовещенск Пермь Сыктывкар Хабаровск Мариуполь Иваново Рязань Липецк Томск Новый Уренгой Новокузнецк Москва".split()]
 
 print("Введи категорию, слово из которой ты хочешь отгадать: 'фрукты', 'музыканты' или 'города' - ", end="")
 c = input()
 flag = True
 if c == 'фрукты' or c == 'музыканты' or c == 'города':
  flag = True
 else:
  flag = False
  while flag != True:
   print("Неправильно.Позови старшего и попробуй снова")
   print()
   c = input("Введи категорию, слово из которой ты хочешь отгадать: 'фрукты', 'музыканты' или 'города' - ")
   if c == 'фрукты' or c == 'музыканты' or c == 'города':
    flag = True
   
 if c == "фрукты":
  f = "Вы угадываете слово из категории:Фрукты "
  word = choice(fruits)
  return word
 if c == "музыканты":
  f = "Вы угадываете слово из категории:Музыканты и музыкальные группы"
  word = choice(musician)
  return word
 if c == "города":
  f = "Вы угадываете слово из категории: города"
  word = choice(city)
  return word
  
get_word()

# функция получения текущего состояния
def display_hangman(tries):
    stages = [ # финальное состояние: голова, торс, обе руки, обе ноги
                '''
                   --------
                   | |
                   | O
                   | \\|/
                   | |
                   | / \\
                   -
                ''',
                # голова, торс, обе руки, одна нога
                '''
                   --------
                   | |
                   | O
                   | \\|/
                   | |
                   | / 
                   -
                ''',
                # голова, торс, обе руки
                '''
                   --------
                   | |
                   | O
                   | \\|/
                   | |
                   |      
                   -
                ''',
                # голова, торс и одна рука
                '''
                   --------
                   | |
                   | O
                   | \\|
                   | |
                   |     
                   -
                ''',
                # голова и торс
                '''
                   --------
                   | |
                   | O
                   | |
                   | |
                   |     
                   -
                ''',
                # голова
                '''
                   --------
                   | |
                   | O
                   |    
                   |      
                   |     
                   -
                ''',
                # начальное состояние
                '''
                   --------
                   | |
                   |      
                   |    
                   |      
                   |     
                   -
                '''
    ]
    return stages[tries]
#display_hangman()

def play(word):
 global tries
 print()
 print(' Давайте играть в угадайку слов!')
 print()
 print("Что бы угадать слово - Вам нужно вводить по одной букве, либо слово целиком(иначе игра затребует повторного ввода и не засчитает попытку).")

 print()
 print()
 print("У вас 6 попыток, чтобы спасти человечка от виселицы.")
 print()
 print("Удачи :)")
 print()
 print(f)
 
 word = word.upper()
 word_completion = list()
 word_completion.append(word[0])
 for alpha in word[1:-1]:
  if alpha.isspace() == True:
   word_completion.append(" ")
  else:
   word_completion.append("_")
 word_completion.append(word[-1])
# word_completion = '_' * (len(word)-2)#строка, содержащая символы _ на каждую букву задуманного слова
 cv = False
 guessed = False # сигнальная метка
 guessed_letters = [] # список уже названных букв
 guessed_words = [] # список уже названных слов
 guessed_true_words = [] # список.правильных слов
 tries = 6 # количество попыток
 print(display_hangman(tries))
 print(f"Количество попыток:{tries}")
 print(*word_completion)
 
 while guessed != True:
  guess = input().upper()
  print()
  print(f)
  
  if guess.isdigit() == True: # защита от дурко
   cv = False
   while cv == False:
    print("Неккоректный ввод. Попробуйте еще раз: ", end="")
    guess = input().upper()
    if guess.isdigit() == False:
     cv = True # /защита от дурко
     
  if len(guess) == 1:
   guessed_letters.append(guess)
   print(f"Названные буквы/пробел:{guessed_letters}")
   print()
# print(f"Количество попыток:{tries}")
# print(display_hangman(tries))
  if len(guess) > 1 and guess not in word:
   guessed_words.append(guess)
   print(f"Названные слова:{guessed_words}")
   print()
  if len(guess) > 1 and guess in word:
   guessed_true_words.append(guess)
   print(f"Названы входящие сочетания букв :{guessed_true_words}")
   print()
  if guess == "":
   print("введена пустая строка, попробуйте еще раз")
# print(f"Количество попыток:{tries}")
  if guess == word:
   word_completion = guess
   guessed = True
  if guess in word:
   for i in range(len(word)):
    if word[i] == guess:
     del word_completion[i]
     word_completion.insert(i, guess)
   print(*word_completion)
   if "".join(word_completion) == word:
    guessed = True
    print()
    print("Поздравляем, вы угадали слово! Вы победили!")
  else:
   tries -=1
   print(display_hangman(tries))
   print(f"Количество попыток:{tries}")
   print(*word_completion)
  if tries == 0:
   print("Человечек не смог смириться с вашей т_ _ _ _ _ _ ю и повесился. Очень жаль :(")
   print(f"А слово было {word}")
   break
play(word)
display_hangman(tries)
print()
agn = input("Хотите попробовать еще раз? Напишите - 'да' или что угодно: ")
print()
if agn == "да":
 while agn == "да":
  get_word()
  play(word)
  display_hangman(tries)
  agn = input("Хотите попробовать еще раз? Напишите - 'да' или что угодно: ")
print()
print("Заходите еще :)")