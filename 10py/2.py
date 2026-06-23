try:
    num=int(input("enter a number:"))
    result=10/num
    print("result:",result)
except valueerror:
     print("error:invalid input!please wnter a valid number")
except zerodivisionerror:
     print("error:division by zero!")
