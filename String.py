# print("hello ji");
# a=13;
# b=65;
# c=a+b;
# print(c);
# age=19;
# name='sanjana';
# print(name)
# print(type(name));
# s1='this is my string inbuilt class'
# len (name);

# print(s1);
# print(type(s1))
# name.find('s');    
# print(name)

# a='sanjana rathore'
# print(a)

# b="My name is sanjana rathore. "
# print(b)

# c='''My name is sanjana rathore
# I from Dasanawal. I compled Bsc computer science in P.G college khargone.'''
# print(c)
# len(a)
# print(a)
# c.find('s')
# print(c)

# d="hello ji"
# d[0:3]
# d[1:6:2]
# print(d)

# x="hello world:"
# print(len(x))

# txt="the best thing in life are free !";
# print("free" in txt)
# if "free" in txt :
#     print("yes, 'free' is present")


# age1=25;
# txt1=f"my name is sanjana , I am {age1}"
# print(txt1)

# print(bool("hello"))
# print(bool(33))
# #print(bool(12,33,44))

# class myClass():
#     def __len__(self):
#         return 0;
# myobj= myClass()
# print(bool(myobj))

# print(isinstance(a,int))

thislist=["apple","banana","cherry"]
# for x in thislist:
#     print(x)

# for i in range(len(thislist)):
#     print(thislist[i])

# i=0;
# while i<len(thislist):
#     print(thislist[i])
#     i=i+1

# fruits=["apple","banana","cherry","Kiwi","mango"]
# newlis=[];

# for x in fruits:
#     if "a" in x:
#         newlis.append(x)

# print(newlis)

# newlis=[x for x in fruits if "a" in x]
# print(newlis)
# x=1
# newlist=[x for x in range(10)]
# print(x);

# def myfunc(n):
#     return abs(n)

# thislist=[100,23,50,60,89]
# thislist.sort(key=myfunc)
# print(thislist)


# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

# (green, yellow, *red) = fruits

# print(green)
# print(yellow)
# print(red)


# tuple1 = ("a", "b" , "c")
# tuple2 = (1, 2, 3)

# tuple3 = tuple1 + tuple2
# print(tuple3)

# fruits = ("apple", "banana", "cherry")
# mytuple = fruits * 2

# print(mytuple)

# myset = {"apple", "banana", "cherry"}
# myset.add("orange")
# print(myset)
# print(type(myset))


# thisset = {"apple", "banana", "cherry"}
# tropical = {"pineapple", "mango", "papaya"}

# thisset.update(tropical)

# print(thisset)
# thisset.remove("banana")
# print(thisset)
# car = {
# "brand": "Ford",
# "model": "Mustang",
# "year": 1964
# }

# x = car.items()

# print(x) #before the change

# car["year"] = 2020

# print(x) #after

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# for x in thisdict:
#   print(x)

# thisdict.popitem()
# print(thisdict)

# if "model" in thisdict:
#   print("Yes, 'model' is one of the keys in the thisdict dictionary")

myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

print(myfamily["child2"]["name"])


for x, obj in myfamily.items():
  print(x)

  for y in obj:
    print(y + ':', obj[y])
