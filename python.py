from datetime import time


print('Hello world') #console.log
print(type('')) #check tipo

variable = "valor" #declaración de variables

variable1, variable2, variable3 = 'valor1', 'valor2', 'valor3'
"""
nombre = input("Ingresar nombre/s: ")
apellido = input("Ingresar apellido/s: ")
infoUser= {
 'Nombre': nombre,
 'Apellido': apellido
}

print("Nombre: ", infoUser['Nombre'],"\n", "Apellido: ", infoUser['Apellido'])
"""
#se comentan muchas lineas con """

hello = "Hello world"
hello_to_list = list(hello) #convierte a lista
print(hello_to_list)
"""
radius = input("Ingresar radio del circulo: ")
area = 3.14 * int(radius) ** 2
print("Area: ", area, 'cm²')

perimeter = 2*int(radius) *3.14
print("Perimeter: ", perimeter, 'cm')
j = 4
print('Complex number: ', 1 + 1j)
"""
print(3 > 2)     # True, because 3 is greater than 2
print(3 >= 2)    # True, because 3 is greater than 2
print(3 < 2)     # False,  because 3 is greater than 2
print(2 < 3)     # True, because 2 is less than 3
print(2 <= 3)    # True, because 2 is less than 3
print(3 == 2)    # False, because 3 is not equal to 2

language = 'language of programming'
a,b,c,d,e,f,g,h,i,j,k,l,m,n,ñ,o,p,q,r,s,t,u,v = language # unpacking sequence characters into variables
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(i)
print(j)
print(k)
print(l)
print(m)
print(n)
print(ñ)
print(o)
print(p)
print(q)
print(r)
print(s)
print(t)
print(u)
print(v)

print('First letter: ', language[0]) # First letter:  P

"""
word = input("Ingrese palabra: ")
for i in range(len(word)):
    print(word[i])
    i +=1
"""

print(language.count('g')) # count a specific character in a string
print(language.count('g', 0, 10)) # count a specific character in a string from index 0 to 10


#arrays

lst = [1, 2, 3, 4, 5]
item1, item2, item3, *rest = lst # unpacking sequence into variables
print(item1) # 1
print(rest) # [4, 5]

print(lst[0:4]) # [1, 2, 3, 4]
print(lst)
array = []
for i in range(7):
    array.append('.')
    array.insert(0, '-')
    print(array)

    
for j in range(7):
    array.remove('.')
    del array[0]
    print(array)

#tuples
tpl = tuple()

tpl = (1, 2, 3, 4, 5)
print(tpl) # (1, 2, 3, 4, 5)
print(6 in tpl) # False
list = list(tpl) # convert tuple to list}
list.append(6)
tpl = tuple(list) # convert list to tuple
print(tpl) # (1, 2, 3, 4, 5, 6)
print(6 in tpl) # True

tpl1 = ('a', 'b', 'c')
tpl2 = ('d', 'e', 'f')
tpl3 = tpl1 + tpl2 # concatenate tuples
print(tpl3) # ('a', 'b', 'c', 'd', 'e', 'f')