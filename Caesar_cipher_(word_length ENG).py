# шифр цезаря со сдвигом с длиной слова
def ave_cezar(a):
 
 en = "abcdefghijklmnopqrstuvwxyz"
 v = [i for i in a if i.isalpha() == True or  i.isspace() == True]
 c = [i for i in "".join(v).split()]
 g = str()
 
 for alpha in a:
  
  if alpha.isdigit() == True:
   return a
   
  if alpha.islower() == True:
   en = en.lower()
  if alpha.isupper() == True:
   en = en.upper()
  if alpha.isspace() == True:
    del c[0]
  if alpha in en:
   y = (en.index(alpha) + len(c[0])) % len(en)
   g += en[y]
  if alpha.isalpha() == False:
   g+= alpha
   
 return g
 
print(ave_cezar(input()))