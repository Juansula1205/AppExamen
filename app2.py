#Vamos a crear un programa que permita registrar las notas de los alumnos en un examen, aplicarles un examen rápido de matemáticas (generado aleatoriamente) 
# guardar sus resultados y, al final, generar un reporte estadístico


import random
import time


registro_alumnos = {} #Empezamos creando un diccionario vacío para almacenar los nombres y notas de los alumnos

def students_grades(): #Aqui definimos la funcion de las notas de los alumnos
    input("\nBienvenido al examen")
    input("Solo tienes 5 segundos para responder cada pregunta")
    print("Para comenzar debera ingresar su nombre\n")

    nom = input("Nombre: ")

    if nom != "/end": #Si el usuario escribe /end, el programa se detendra
        # Generar nuevos valores aleatorios para cada estudiante
        valor1S, valor2S = random.randint(1, 100), random.randint(1, 50)
        valor1M, valor2M = random.randint(1, 10), random.randint(1, 10)

        limite_tiempo = 7 #Agregamos un limite de tiempo en segundos para responder cada pregunta

        my_limite_sum = False #Variables para verificar si se respondio a tiempo
        my_limite_plus = False

    #Vamos a hacer que si el usuario responda con un string en vez de un numero, el programa le pida que ingrese un numero valido    
        while True:
            try: #Lo que hacemos aqui es intentar ejecutar el bloque de codigo dentro del try
                inicio_suma = time.time() #Registramos el tiempo de inicio antes de pedir la respuesta
                exa = int(input(f"Cuanto es {valor1S} + {valor2S}: "))
                final_suma = time.time() #Registramos el tiempo final despues de que el usuario respondio

                tiempo_total_suma = final_suma - inicio_suma #Calculamos el tiempo total que tomo responder la pregunta
                if tiempo_total_suma >= limite_tiempo: #Si el tiempo total es mayor al limite establecido
                    print(f"Te demoraste demasiado \n tiempo: {round(tiempo_total_suma)} seg") #Redondeamos el tiempo total para que se vea mejor
                    exa = -999 #Asignamos un valor que nunca sera correcto para indicar que se respondio fuera de tiempo
                else:
                    print(f"tiempo: {round(tiempo_total_suma)} seg") #Si se respondio a tiempo, mostramos el tiempo que tomo
                    my_limite_sum = True

                inicio_multi = time.time()
                exa2 = int(input(f"Cuanto es {valor1M} * {valor2M}: "))
                final_multi = time.time()

                tiempo_total_multi = final_multi - inicio_multi
                if tiempo_total_multi >= limite_tiempo:
                    print(f"Te demoraste demasiado \n tiempo: {round(tiempo_total_multi)} seg")
                    exa2 = -999
                else:
                    print(f"tiempo: {round(tiempo_total_multi)} seg")
                    my_limite_plus = True
                
                
                break #Si todo sale bien, salimos del bucle

            except ValueError: #Si ocurre un error de tipo ValueError, ejecutamos el bloque dentro del except
                print("Ingrese un numero entero valido")

        res = valor1S + valor2S #Aqui calculamos la respuesta correcta del examen
        res2 = valor1M * valor2M 

        acierto_suma = (exa == res and my_limite_sum) #Aqui verificamos si la respuesta es correcta y si se respondio a tiempo
        acierto_multi = (exa2 == res2 and my_limite_plus) #Lo mismo para la multiplicacion

        if acierto_suma and acierto_multi: #Aqui comparamos la respuesta del usuario con la respuesta correcta que nos brindo el programa tanto la suma como la multiplpicacion y en su defecto el tiempo
            print(f"\nSuma-Respuesta correcta: {res}") #Aqui mostramos la respuesta correcta de la suma
            print(f"Multiplicación-Respuesta correcta: {res2}") #Aqui mostramos la respuesta correcta de la multiplicacion
            print("\nexcelente") #Si ambas respuestas son correctas, el alumno obtiene la nota maxima
            nota_final = 10
        elif acierto_suma or acierto_multi:
            print(f"\nSuma-Respuesta correcta: {res}") 
            print(f"Multiplicación-Respuesta correcta: {res2}")
            print("\nNada mal") #Pero si solo una de las respuestas es correcta, obtiene una nota intermedia
            nota_final = 5
        else:
            print(f"\nSuma-Respuesta correcta: {res}")
            print(f"Multiplicación-Respuesta correcta: {res2}")
            print("\nSuma y multiplicación incorrectos, o talvez se te acabo el tiempo") #Y por ultimo, si ambas respuestas son incorrectas, obtiene la nota minima
            nota_final = 1
            
        registro_alumnos[nom] = nota_final #Aqui guardamos el nombre del alumno y su nota en el diccionario
        print(f"\nLa nota de {nom} es {nota_final}")  #Finalmente, imprimimos la nota del alumno
        return True #Si todo sale bien, la funcion devuelve True para que el programa siga ejecutandose
    else:
        print("\nSaliendo del programa...")
        print("\nLas nota de los estudiantes son:\n")
        reg = registro_alumnos.items()
        for nombre, nota in reg:
            print(f"{nombre.upper()}: {nota}\n")
        return False #Si el usuario escribe /end, la funcion devuelve False para que el programa se detenga

while True:
    if not students_grades(): #Si la funcion devuelve False,
        break #el programa se detiene

# max_key, max_value = max(registro_alumnos.items(), key=lambda x: x[1])   #Por donde empiezo, haber: max() es una funcion incorporada que devuelve el valor maximo de un iterable o de varios argumentos
# #registro_alumnos.items() devuelve una vista de los pares clave-valor del diccionario registro_alumnos
# #key=lambda x: x[1] es una funcion lambda que toma un par clave-valor x y devuelve su valor (el segundo elemento del par) osea las notas en este caso

# print(f"Estudiante con la mejor nota, FELICITACIONES: {max_key.upper()} con nota {max_value}")
# print("")
# min_key, min_value = min(registro_alumnos.items(), key=lambda x: x[1])
# print(f"Estudiante con la PEOR nota, que tristeza: {min_key.upper()} con nota {min_value}")
# print("")
# print("ambos")

#El codigo de arriba lo comente para cambiar la forma en que se muestran las notas maxima y minima, ya que no mostraba bien los resultados cuando habia empates
# asi que hice lo siguiente:

if len(registro_alumnos) > 0:  #Verificamos si el diccionario esta vacio
    max_value = max(registro_alumnos.values()) #Lo que hacemos aqui es obtener el valor maximo de las notas del diccionario
    max_key = [clave.upper() for clave, valor in registro_alumnos.items() if valor == max_value] #Luego, usamos una lista por comprension para obtener todas las claves (nombres de los estudiantes) que tienen la nota maxima

    min_value = min(registro_alumnos.values()) #Hacemos lo mismo para la nota minima
    min_key = [clave.upper() for clave, valor in registro_alumnos.items() if valor == min_value]

    print(f"Estudiante(s) con la mejor nota, FELICITACIONES: {', '.join(max_key)} con nota {max_value}") #Usamos el metodo join para unir los nombres de los estudiantes con la nota maxima en una sola cadena, separados por comas
    print(f"Estudiante(s) con la PEOR nota, que tristeza: {', '.join(min_key)} con nota {min_value}")

    #Hacemos el calculo del promedio de las notas de los estudiantes
    Mysum = sum(registro_alumnos.values())

    Longitud = len(registro_alumnos)

    Promedio = (Mysum/Longitud)

    print(f"\nEl promedio de todos los estudiantes es: {Promedio:.1f}") #Mostramos el promedio con dos decimales
else:
    print("No se registraron alumnos\n")
