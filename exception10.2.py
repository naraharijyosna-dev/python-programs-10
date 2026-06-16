try:
    num=int(input("enter anumber:",))
    result=10/num
    print("result:",result)
except valueerror:
    print("error:invalid input!please enter avalid number:")
except zerodivisionerror:
    print("error:division by zero")
