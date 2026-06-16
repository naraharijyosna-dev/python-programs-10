try:
    num=int(input("enter anumber:"))
    result=10/num
except valueerror:
    print("error:invalid input!please enter a valid number.")
except zerodivisionerror:
    print("error:division by zero!")
else:
    print("result:",result)
