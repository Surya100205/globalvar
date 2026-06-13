'''a=2
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''

'''a=3
def check1():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''

'''a=4
b=8
def check2():
    a=6
    print("iside value is",a)
    a=10
    print("updated value is",a+5)
    b=12
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''


#usage of local keyword
#when user wants to acess the global variable inside the function directly and carry forwadr he updated value even outside the function then we need  to use global keyword

'''a=5
def final():
    global a,b
    print("inside value is ",a)
    a=7
    print("updated value is",a)
    #global
    b=15
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

#railway ticket
'''def railway_ticket():
    ticket = 1000
    gender = input("Enter gender (m/f): ").lower()
    age = int(input("Enter age: "))

    if gender == "m":
        if age >= 60:
            print("Senior citizen")
            ticket = ticket - (30/100 * ticket)
        else:
            print("Normal ticket")

    elif gender == "f":
        if age >= 60:
            print("Senior citizen")
            ticket = ticket - (50/100 * ticket)
        else:
            print("Normal citizen")
            ticket = ticket - (30/100 * ticket)

    print("Ticket price =", ticket)

while True:
    railway_ticket()'''
            
                

#ascii
'''print(chr(90))'''



'''for i in range(65,91):
    print(chr(i),"=",i,end=",")
for i in range(97,123):
    print(chr(i),"=",i,end=",")'''


'''while True:
    name =input("\nenter the name")
    for ch in name:
        print(ch, "->", ord(ch),end=" ")'''
