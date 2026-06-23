try:
    file=open("myfile.txt","r")
except Ioerror:
    print("error:unable to read the file!")
finally:
    file.close()
