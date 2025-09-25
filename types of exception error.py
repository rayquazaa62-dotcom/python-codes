#errors

try:
    f=open("data.txt")
except Exception as e:
    print("error:",e)
finally:
    print("File handling attempted")
