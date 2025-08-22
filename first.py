# a=int(input("enter: "))
# b=int(input("enter: "))
#print(a+b)

# in python 1==1.0


import random
import math

random_num = math.floor(random.random()*3)


x=89.434224
# print(round(x,3))

# print(f"the result is {x}")


# STRINGS
str1="my name is "
str2="ansh"
str=str1+str2

# l=len(str)
# print(str[1:4])
# print(str[ :-1])
# print(str[1:11:2])
# print(str.endswith("sh"))
# print(str.capitalize())
# print(str.replace("m","o"))
# print(str.find("a"))   #gives the first occurance
# print(str.count("a"))  #gives the number of occurances



# if condition:
#     
# elif condition:
#     
# else:
#     




#LISTS

details=["ansh",24,56.6,"asn"]
nums=[4,6,2,7,3,7,0]

# print(details[2])
# print(details[1:4])
# print(len(details))

# details.append("abc")
# print(details)
# details.reverse()
# print(details)
# details.insert(1,"qwerty")
# print(details)
# details.pop(2)   #removes element at the index
# print(details)

# nums[0]=1221
# print(nums.count(7))
# nums.sort()
# print(nums)
# nums.sort(reverse=True)
# print(nums)
# nums.remove(7)   #removes the element's first occurance
# print(nums)
# print(max(nums))




#TUPLES    (immutable)

tup=(2,"ansh",3,"abc",6,3,5.5,3)
tup1=(2,)    #without comma tuple recognizes the element as an int value or if single string or float value is written it doesn't recognize them as a tuple
#slicing works in tuples too

# print(tup.index(3))    #returns the index of the element's first occurance
# print(tup.count(3))






#LOOPS

# n=int(input())

# sum=0
# i=0
# while i<=n:
#     sum+=i
#     i+=1


# for i in range(1,n+1):
#     sum+=i
# print(sum)


# idx=0
# num=[1,2,63,15,1,3]
# for i in num:
#     if i==15:
#         print(idx)
#         break
#     idx+=1
# else:
#     print("not found")


# for i in range(10):         #range(stop)
#     pass

# for i in range(1,10):       #range(start,stop)
#     pass

# for i in range(1,10,2):     #range(start,stop,step(or increment))
#     pass

# for i in range(10,1,-2):
#     print(i)


# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)




def calculate(numbers):
    print(__name__)
    total=0
    for num in numbers:
        total+=num
    return total

# total=calculate(nums)
# print(total)

def calc(n):
    if n==1:
        return 1
    return n+calc(n-1)

# print(calc(5))



# if __name__=="__main__":
#     print("first")





#DICTIONARIES

dic={"a":"A", "b":"B", "c":"C"}
# print(dic["b"])
dic["d"]="D"
# print(dic)


# for key in dic:
#     print(key,": ",dic[key])

# if "a" in dic:
#     print("a")

# dic.clear


# del dic["c"]
# print(dic.items())
# print(dic.keys())
# print(dic.get("a"))
# dic.update({"d":"DD"})
# print(dic)





#SETS       #immutable

s={1,3,63,13,"gdr",32.54,3,1,13}
# print(s,"length: ",len(s))                #sets return unique values.     returns values in an unordered way everytime it is printed

empty_set=set()
empty_set.add(43)
empty_set.add(13)
empty_set.add("13")
empty_set.add("asd")
empty_set.add("asasaxd")
empty_set.add(12)
empty_set.remove(12)
# empty_set.clear()

# rem=empty_set.pop()      #removes a random element from the set and returns the value
# print(rem)

# print(empty_set)

# print(s.union(empty_set))
# print(s.intersection(empty_set))

