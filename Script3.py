numerovlan = int(input("Introduzca el nuemero de su VLAN: "))
if numerovlan >= 1 and numerovlan <= 1005:
    print("Esta es una Vlan normal.")
elif numerovlan >= 1006 and numerovlan <= 4096:
    print("Esta es una Vlan extendida. ")
else:
    print("Esta Vlan no corresponde a ninguna")
