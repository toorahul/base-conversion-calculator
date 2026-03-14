#Program for Base Conversion one form to another form 
s = """
=======================================================
             Base Conversion Calculator
=======================================================

               1. Decimal to Binary 
               2. Decimal to Octa 
               3. Decimal to Hexa 

        ---------------------------------

               4. Binary to Decimal
               5. Binary to Octa 
               6. Binary to Hexa 

        ----------------------------------

               7. Octa to Deciaml 
               8. Octa to Binary
               9. Octa to Hexa 
            
        ------------------------------------
               10. Hexa to Decimal 
               11. Hexa to Binary 
               12. Hexa to Octa 

=============================================================
"""

print (s)
ch = int(input("Enter Your Choice "))
match (ch):
    case 1|2|3:
        d = int(input("Enter Deciaml Number: "))
        bv = bin(d)
        ov = oct(d)
        hv = hex(d)
        print("Bin({}) = {}".format(d,bv))
        print("Oct({}) = {}".format(d,ov))
        print("Hex({}) = {}".format(d,hv))

    case 4|5|6:
        x = input("Enter Binary Value Preceded with 0b: ")
        dv = int(x,2) #Here 2 is the base value of Binary Number
        ov = oct(int(x,2))
        hv = hex(int(x,2))
        print("Dec({}) = {}".format(x,dv))
        print("Oct({}) = {}".format(x,ov))
        print("Hex({}) = {}".format(x,hv))

    case 7|8|9:
        x = input("Enter Octal Value Preceded with 0o: ")
        dv = int(x,8)  # Here 8 is the Base Value of Octa NUmber
        bv = oct(int(x,8))
        hv = hex(int(x,8))
        print("Dec({}) = {}".format(x,dv))
        print("Oct({}) = {}".format(x,bv))
        print("Hex({}) = {}".format(x,hv))
    
    case 10|11|12:
        x = input("Enter Hex Decimal Value Preceded with 0x: ")
        dv = int(x,16) # Here 16 is the base value of Hexa Number
        bv = bin(int(x,16))
        ov = oct(int(x,16))
        print("Dec({}) = {}".format(x,dv))
        print("Bin({}) = {}".format(x,bv))
        print("Oct({}) = {}".format(x,ov))
    case _:
        print("Your selection of Operation is wrong - Try again ")
