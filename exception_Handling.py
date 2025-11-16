# xception Handling : xception handling ka use isliye kiya jata hai taaki agar programe me koi error 
# aaye toh wo programe ruke na 
# try: jahan error aane ka doubt ho
# except : jahan hum error ko safely handle krte h

try:
    x = 10 / 0
except ZeroDivisionError:
    print("cannot divide by zero")    

try:
    num = int("abc")
except ValueError:
    print("Invalid number!")

try:
    print(10/0)
except:
    print("error occurred!")
finally:
    print("This will always run")    


try:
    x = 20 / 5
    print(x)
except ZeroDivisionError:
    print("You can not divide by zero")                


# Example: ValueError, TypeError, NameError, IndexError, KeyError, 
# Exception (catch all)
try:
    a = 20 / 5
    print(a)
except ValueError:
    print("Value error occurred")

#Catch ALL errors — most useful
#Agar aapko pata nahi kaunsa error aayega, to:

try:
    a = 20 / 5
    print(a)
except Exception as e:
    print("An error occurred:", e)

try:
    a = 20 / 5
    print(a)
except ZeroDivisionError:
    print("You cannot divide by zero!")    