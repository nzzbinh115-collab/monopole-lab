print("Xin chao monopole-lab")
import math
import numpy as np
import matplotlib.pyplot as plt 
h=6.62607015e-34
e=1.602176634e-19
g_D=h/e
print(g_D)
def từ_trường(g,r):
    return g/(4*math.pi*r*r) 
print(từ_trường(1*g_D,1e-9))
r=np.linspace(1e-9,10e-9,50)
print(r)
print(từ_trường(g_D,r))
B=từ_trường(g_D,r)
plt.loglog(r,B)
plt.show()
