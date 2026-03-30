coders={"1":{"id":1025436,
            "nombre":"jonathan",
            "apellido":"escorcia",
            "lvl_english":"A-1",
            "edad":20 
            },
        
       "2":{"id":1022563,
            "nombre":"zero",
            "apellido":"night",
            "lvl_english":"A-2",
            "edad":24
            },
       "3":{"id":1236445,
            "nombre":"solomon",
            "apellido":"kane",
            "lvl_english":"B-2",
            "edad":29
            },
       "4":{"id":1356459,
            "nombre":"cid",
            "apellido":"de la luz",
            "lvl_english":"C-1",
            "edad":25
            }
}
def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: Debes ingresar un número válido.")


nice=False
while not nice:
    print("1.agregar coder")
    print("2.eliminar coder")
    print("3.ver datos de coder")
    print("4.salir")

    select=leer_entero("digite que desea hacer(1,2,3 o 4):")

    if select==1:
        id = leer_entero("digite su numero de id:")
        nombre = input("digite un nombre: ")
        apellido = input("digite un apellido:")
        edad = leer_entero("digite su edad:")
        ingles = input("digite su nivel de ingles:")
        nuevo_coder = str(len(coders) + 1)
        coders [nuevo_coder]= {"id":id,"nombre":nombre, "apellido": apellido,"edad": edad, "lvl_english": ingles}
        print("agregando coder\n")

    elif select == 2:
        numero = input("digite el numero: ")

        if numero in coders:
            nombre = coders[numero]["nombre"]
            del coders[numero]
            print("eliminaste", nombre,"\n")
        else:
             print("Ese coder no existe\n")

    elif select==3:
        busqueda = leer_entero("digite el id del coder que desea buscar:")
        coder_encontrado = None
        for llave, datos in coders.items():
            if datos["id"] == busqueda:
                coder_encontrado = datos
        if coder_encontrado:
            print(coder_encontrado,"\n")
        else:
            print("coder no encontrado\n")
        
        
    elif select ==4:
        print("gracias por usar nuestro servicio")
        nice=True
        