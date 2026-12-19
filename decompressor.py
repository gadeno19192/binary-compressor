

inputofcompressed = input("put compressed string here")




if "." in inputofcompressed:
    variable1 = float(inputofcompressed) * 65536
    variable3 = int(variable1)
    variable5 = bin(variable3)
    print(variable5)
else:
    variable2 = int(inputofcompressed) * 65536
    variable4 = bin(variable2)
    print(variable4)



