
text1 = 'Hola'
text2 = "Holaaa"

text3="""
Hola,
Mi nombre es Eva
y soy de Canarias
"""
#Concatenación
name='Eva'
lastname='Alonso'

#full_name = name + ' ' + lastname #no es buena práctica
print(text1)
print(text2)
print(text3)

full_name = f'{name} {lastname}'
print(full_name)
age = 50
message = f'{full_name}, tienes {age} años'
print(message)