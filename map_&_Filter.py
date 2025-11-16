# Map & Filter :har element pr function apply hoa hai.

#Map
nums = [1,2,3,4]
squared = list(map(lambda x: x**2, nums))
print(squared)

#Filter : select item based on condition.
# (sirf wo value return hoti h jo condition true hoti hain)

nums = [1,2,3,4,5]
even = list(filter(lambda x: x % 2 ==0, nums))
print(even)