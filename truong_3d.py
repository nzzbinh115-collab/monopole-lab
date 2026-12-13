import math
import numpy as np
import matplotlib.pyplot as plt

# Hằng số và hàm: chép lại từ thu_nghiem.py vì file mới không nhớ gì
h=6.62607015e-34
e=1.602176634e-19
g_D=h/e

def từ_trường(g,r):
    return g/(4*math.pi*r*r)

# Lưới điểm 3D: mỗi trục 4 điểm từ -1 nm đến 1 nm (không có số 0)  
x = np.linspace(-1e-9,1e-9,4)
y = np.linspace(-1e-9,1e-9,4)
z = np.linspace(-1e-9,1e-9,4)
X, Y, Z = np.meshgrid(x, y, z)

# Khoảng cách từ mỗi điểm tới monopole đặt ở gốc toạ độ
r = np.sqrt(X**2 + Y**2 + Z**2)

# Độ lớn của B tại mỗi điểm, rồi chia thành ba thành phần
B_lon=từ_trường(g_D,r)
Bx=B_lon*X/r
By=B_lon*Y/r
Bz=B_lon*Z/r

# Vẽ mũi tên trường và chấm đỏ là monopole ở tâm
fig=plt.figure()
ax=fig.add_subplot(projection='3d')
ax.quiver(X, Y, Z, Bx, By, Bz, length=5e-10/B_lon.max())
ax.scatter(0,0,0,color='red',s=80)
plt.show()