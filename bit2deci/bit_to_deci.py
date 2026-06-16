#Asking for input
def get_input():
    print("Enter bit: ")
    bit_input = input()
    return bit_input

#Checks valid input for bit using sets
def check_input_bit(string_in):
    if set(string_in) == {'0', '1'} and len(string_in) == 8:
        return True
    else:
        return False

#Checks valid input for decimal with try-except
def check_input_deci(string_in):
    try:
        temp = int(string_in)
        if temp > 0 and temp < 256:
            return True
        else:
            return False
            print("Number must be between 0 and 255")
    except:
        return False

#Converting bit to decimal using while loop and match-cases
def bit_to_deci_match(bit_in):
    deci = 0

    i = 0
    while i < 8:
        match i:
            case 0:
                deci += 128 if bit_in[i] == "1" else 0
            case 1:
                deci += 64 if bit_in[i] == "1" else 0
            case 2:
                deci += 32 if bit_in[i] == "1" else 0
            case 3:
                deci += 16 if bit_in[i] == "1" else 0
            case 4:
                deci += 8 if bit_in[i] == "1" else 0
            case 5:
                deci += 4 if bit_in[i] == "1" else 0
            case 6:
                deci += 2 if bit_in[i] == "1" else 0
            case 7:
                deci += 1 if bit_in[i] == "1" else 0
        i += 1
    return deci

#Converting bit to decimal using for loop
def bit_to_deci_for(bit_in):
    numbers = [128, 64, 32, 16, 8, 4, 2, 1]
    deci = 0

    for i in range(8):
        if bit_in[i] == "1":
            deci += numbers[i]

    return deci

#Converting decimal to bit using for loop
def deci_to_bit(deci_in):
    numbers = [128, 64, 32, 16, 8, 4, 2, 1]

    temp = int(deci_in)
    bit = ""
    
    for i in numbers:
        if (temp - i) >= 0:
            temp = temp - i
            bit += "1"
        else:
            bit += "0"
    
    return bit

#Test for bit to decimal
def test_btd():
    temp = get_input()
    if check_input_bit(temp):
        print(bit_to_deci_for(temp))
    else:
        print("Invalid input")

#Test for decimal to bit
def test_dtb():
    temp = get_input()
    if check_input_deci(temp):
        print(deci_to_bit(temp))
    else:
        print("Invalid input")

test_btd()
test_dtb()
