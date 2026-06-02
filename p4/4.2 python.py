def check_even_odd(number):
    if number%2==0:
        return "even"
    else:
        return "odd"
num=int(input("enter anumbe:"))
result=check_even_odd(num)
print("the number is",result)
