nombre = "Pedro y Axel"

print(nombre.lower())
print(nombre)
print(nombre.capitalize())
print(nombre.title())
print(nombre.swapcase())
~~~
## Longitud y busqueda
~~~
print(len(nombre))                   
print(nombre.startswith("Pe"))      
print(nombre.endswith("ro"))         
print(nombre.find("e"))              
~~~
## Reemplazar y dividir
~~~
print(nombre.replace("Pedro", "Axel"))       
print(nombre.split("e"))                      
~~~
## Eliminar espacios
~~~
texto = "   Hola Pedro   "
print(texto.strip())   
print(texto.lstrip())  
print(texto.rstrip())  
~~~
## Unir cadenas
~~~
letras = ["P", "e", "d", "r", "o"]
print("".join(letras))             
print("-".join(letras))          
~~~
## Validaciones
~~~
print(nombre.isalpha())         
print("123".isdigit())          
print("Pedro123".isalnum())     
print("   ".isspace())          
~~~