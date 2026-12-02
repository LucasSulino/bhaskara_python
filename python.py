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

def calculoX1(a ,b, c: float) -> float:
    if(delta(a, b, c) < 0):
        print("Seu delta deu Negativo, portanto, não existem raízes reais")
    else:
        return (-b + math.sqrt(delta(a, b, c))) / (2 * a)
        
# calcular a raiz x2

def calculoX2(a, b, c: float) -> float:
        if calculoX1(a, b, c) is None:
            return None
        else:
            return ( -b - math.sqrt(delta(a, b, c))) / (2 * a)

# exibir as raizes

def exibirResultados(d, x1, x2: float):
    print("Delta =", d)
    print("x1 =", x1)
    print("x2 =", x2)

# programa principal

valorA = valorB = valorC = 0
valores()

delta1 = delta(valorA, valorB, valorC)
xx1 = calculoX1(valorA, valorB, valorC)
xx2 = calculoX2(valorA, valorB, valorC)

exibirResultados(delta1, xx1, xx2)
