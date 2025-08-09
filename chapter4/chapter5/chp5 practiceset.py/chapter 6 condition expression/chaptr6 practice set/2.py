marks1=int(input("enter marks 1:"))
marks2=int(input("enter marks 2:"))
marks3=int(input("enter marks 3:"))

total_percentage= (100*(marks1+marks2+marks3))/300 
if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print(" congratulations u are passed:",total_percentage)
    print("party hard")


else:
    print("you are dead:",total_percentage)