
print ("""
        Trabajo

1. W = Fx (Xf - Xi)
""")

    
while True:
    opc = int(input('\nopc? '))
    
    if opc == 1:
        
        print()
        Fx = float(input('Fx: ' ))
        Xf = float(input('Xf: ' ))
        Xi = float(input('Xi: ' ))
        print(f'\nW = {Fx * (Xf - Xi)} ')
        
    else:
         break
                    