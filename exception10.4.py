try:
    file=open("my file.txt","r")
except toerror:
    print("error:unable to read the file!")
finally:
    file.close()
