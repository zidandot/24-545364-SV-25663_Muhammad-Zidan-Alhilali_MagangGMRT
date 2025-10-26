import math
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

theta1 = math.radians(int(input("Masukkan sudut pertama: "))) #sudut coxa (dianggap ada aja soalnya ini 3 DOF)
theta2 = math.radians(int(input("Masukkan sudut kedua: "))) #sudut femur
theta3 = math.radians(int(input("Masukkan sudut ketiga: "))) #sudut tibia
L1 = 64 #panjang coxa
L2 = 63 #panjang femur
L3 = 5 #panjang libia

def matHomogeneous(a, alpha, d, theta):
    return np.array([
        [math.cos(theta), -math.sin(theta)*math.cos(alpha),  math.sin(theta)*math.sin(alpha), a*math.cos(theta)],
        [math.sin(theta),  math.cos(theta)*math.cos(alpha), -math.cos(theta)*math.sin(alpha), a*math.sin(theta)],
        [0,               math.sin(alpha),                  math.cos(alpha),                 d],
        [0, 0, 0, 1]
    ])

#transformasi homogeneous nya, yang akan memanggil fungsi 
T1 = matHomogeneous(0, math.pi/2, 0, theta1)   #rotasi coxa 
T2 = matHomogeneous(L1, 0, 0, theta2)          #rotasi femur
T3 = matHomogeneous(L2, 0, 0, theta3)          #rotasi libia

#nilai tranformasi totalnya
Ttotal = T1 @ T2 @ T3 #'@' untuk mengalikan
titikUjung = Ttotal @ np.array([[L3], [0], [0], [1]])  # Titik ujung 
x, y, z = titikUjung[0,0], titikUjung[1,0], titikUjung[2,0]

print(f"x = {x:.2f}, y = {y:.2f}, z = {z:.2f}")

origin = np.array([0, 0, 0, 1])
joint1 = T1 @ origin
joint2 = T1 @ T2 @ origin
joint3 = Ttotal @ origin
end = titikUjung

# Ambil nilai float (bukan array)
x_points = [0,
            joint1[0].item(),
            joint2[0].item(),
            joint3[0].item(),
            end[0].item()]
y_points = [0,
            joint1[1].item(),
            joint2[1].item(),
            joint3[1].item(),
            end[1].item()]
z_points = [0,
            joint1[2].item(),
            joint2[2].item(),
            joint3[2].item(),
            end[2].item()]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(x_points, y_points, z_points, '-o', linewidth=2)

ax.set_xlabel("X axis")
ax.set_ylabel("Y axis")
ax.set_zlabel("Z axis")
ax.set_title("Forward Kinematics Muhammad Zidan Alhilali")

plt.show()