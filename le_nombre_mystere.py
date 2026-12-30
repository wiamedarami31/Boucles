secret = 37
essais = 0

n = int(input("Ton nombre : "))

while n != secret:
    essais += 1

    if n < secret:
        print("Trop petit")
    else:
        print("Trop grand")
    n = int(input("Ton nombre : "))
print("Bravo, trouvé en", essais + 1, "essais")
