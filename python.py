# import biblioteca math
import math
# ler os valores
def valores():
    global valorA, valorB, valorC
    valorA = float(input("A: "))
    valorB = float(input("B: "))
    valorC = float(input("C: "))
   
# calcular o delta

def delta(a, b, c: float) -> float:
    return b ** 2 - 4 * a * c

# calcular a raiz x1

def x1(a ,b, c: float) -> float:
    if(delta(a, b, c) < 0):
        print("Seu delta deu Negativo, portanto, não existem raízes reais")
    else:
        return (-b + math.sqrt(delta(a, b, c))) / (2 * a)
        
# calcular a raiz x2

def x2(a, b, c: float) -> float:
        return ( -b - math.sqrt(delta(a, b, c))) / (2 * a)

# exibir as raizes



# programa principal

valorA = valorB = valorC = 0
valores()

print(delta(valorA, valorB, valorC))
print(x1(valorA, valorB, valorC))
print(x2(valorA, valorB, valorC))