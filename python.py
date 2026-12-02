# ler os valores
def valores():
    global valorA, valorB, valorC
    valorA = float(input("A: "))
    valorB = float(input("B: "))
    valorC = float(input("C: "))
   
# calcular o delta

def delta(a, b, c: float) ->float:
    return b ** 2 - 4 * a * c

# calcular a raiz x1



# calcular a raiz x2


# exibir as raizes



# programa principal

valorA = valorB = valorC = 0
valores()
print (valorA, valorB, valorC)
print(delta(valorA, valorB, valorC))