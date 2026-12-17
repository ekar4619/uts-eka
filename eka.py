#operator aritmatika
a = 5
b = 3 
c = 5

penjumlahan = a + b + c
perkalian = a * b * c
pembagian = a / b
pengurangan = a - b - c
sisabagi = a % b
perpangkatan = a ** b
pembagian_bulat = a // b


print(f"hasil penjumlahan {a} + {b} + {c} = {penjumlahan}")
print(f"hasil perkalian {a} * {b} * {c} = { perkalian}")
print(f"hasil pembagian {a} / {b} = {pembagian}")
print(f" hasil pengurangan {a} - {b} - {c} = {pengurangan}")
print(f"sisabagi {a} % {b} = {sisabagi}")
print(f"hasil perpangkatan {a} ** {b} = {perpangkatan}")
print(f"hasil pembagian_bulat {a} // {b} = {pembagian_bulat}")

#operator assignment

a += 2 #8 a = 5 + 3
a **= 2 #64 a = 8** 3
print(a)

#operator perbandingan
perbandingan = a >= b #64 >= 2 true

x = 7
y = 3
banding = x <= y #false


print(x != y)
print(perbandingan)

#operator logika AND
opAnd = a >= b and x <= y and x != y
opOR = perbandingan or banding or x != y
opNOT = not opOR
print(opAnd)
print(opOR)
print(opNOT)