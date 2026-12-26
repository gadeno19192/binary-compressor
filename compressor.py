import sys

sys.set_int_max_str_digits(0)

number0 = 2**11111


number1 = int(input("put binary string here: "), 2)



compressed = number1 - number0

finalresult = bin(compressed)

print(finalresult)
