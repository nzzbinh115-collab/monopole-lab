print("Xin chao monopole-lab")
import math
h=6.62607015e-34
e=1.602176634e-19
g_D=h/e
print(g_D)
def từ_trường(g,r):
    return g/(4*math.pi*r*r) 
print(từ_trường(2*g_D,1e-9))

