age=int(input("enter ur age:"))
if(age>18):
    print("you are above the age of consent") #the space provided infront means u are in the if condition and that is called indentation
    print("good for u")
elif(age<0):
    print(" u are entering an invaid age:")
elif(age==0):
    print("this is not a valid age:")
else:
    print("you are below the age of consent")
    print("not eligible")

print("end of program:")
# there can be any number of elif statements.
# last else is executed only if all the conditions inside elifs fails
#if elif else ledder
# if else ledder if only if and else