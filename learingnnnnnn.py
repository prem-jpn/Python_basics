x="hello world"
a= 1010
b= 20.5
c= 1+2j
print(type(x))     
print(type(a))
print(type(b))
print(type(c))
name= "dass"
ag= 20
print("my name is", name, "and my age is", ag) 
# can give any name as variable but should not start with number and no special characters except _
# variable names are case sensitive
# multi word variable names can be written in camel case, pascal case or snake case

name =input("type ur beautiful name : ")
print(name)
print("hello " + name)
# in python multiple variables can be assigned in one program it does not give error
a,b,c=input("give values for 3variables : ").split()
print("value of a is", a)
print("value of b is", b)
print("value of c is", c)
#split function is used to split the input values ,.:::Which means input fn only takes one variable for multiple values we use split function to split them into multiple variables, avlothaaaaaaa,,............
firstname=input("type ur first name : ")
lastname=input("type ur last name : ")  
print("your name is " + firstname + lastname)