def convert_hexadecimal_to_decimal(hexadecimal_str:str)->int:
    if len(hexadecimal_str)==0:
        raise ValueError("length of hexadecimal string is zero hence cannot convert into decimal")
    decimal_val = 0
    for char in hexadecimal_str:
        if char not in "0123456789ABCDEFabcdef":
            raise ValueError("we can not convert because hexadecimal can contain only 0-9 and A-F")
        decimal_val = decimal_val *16 +int (char,16)
        
    return decimal_val

if __name__ == "__main__":
    try:
        hexadecimal_str = str(input("Enter a hexadecimal number: "))
        hexadecimal_val:int = convert_hexadecimal_to_decimal(hexadecimal_str)
        print(hexadecimal_val)
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))