import math

theta1 = math.radians(int(input("Masukkan sudut pertama: "))) #sudut femur
theta2 = math.radians(int(input("Masukkan sudut kedua: "))) #sudut tibia
L1 = 64 #panjang femur
L2 = 63 #panjang tibia

x = L1 * math.cos(theta1) + L2 * math.cos(theta1 + theta2) 
z = L1 * math.sin(theta1) + L2 * math.sin(theta1 + theta2) 
print(f"x = {x:.2f}, z = {z:.2f}")