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

radius = input("Ingresar radio del circulo: ")
area = 3.14 * int(radius) ** 2
print("Area: ", area, 'cm²')

perimeter = 2*int(radius) *3.14
print("Perimeter: ", perimeter, 'cm')
