# Unpacking : Unpacking ka matlab h ek hi line me kai value ko alag alag variable 
# me rakhna or python me value swap (badalna) bahut simple hai 
#(Ek hi line me multiple value ko alag alag variable me rakh sakte h)

a = 5
b = 10
a, b = b, a
print(a, b)

x, y, z =[1,2,3]
print(x, y, z)


#*b kabhi bhi pehle element ko nahi lega, kyunki usse pehle a already assign ho chuka hota hai.
a, *b =[10,20,30,40,50]
print(a)
print(b)

# a remove krdiya toh Ab saari values b me chali gayi, kyunki a tha hi nahi.
*b, =[10,20,30,40,50]
print(b)


x, *b = [5, 10, 20, 30]
print(x)
print(b)
