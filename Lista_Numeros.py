numeros = []

for i in range(7):
	n = int(input(f"ingrese el numero {i+1}: "))
	numeros.append(n)

numeros.sort()

print("\nNúmeros ordenados de menor a mayor:")
for n in numeros:
    print(n, end=" ")
