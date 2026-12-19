

inputofcompressed = input("put compressed string here")




if "." in inputofcompressed:
    variable1 = float(inputofcompressed) * 2**256
    variable3 = int(variable1)
    variable5 = bin(variable3)
    print(variable5)
else:
    variable2 = int(inputofcompressed) * 2**256
    variable4 = bin(variable2)
    print(variable4)



