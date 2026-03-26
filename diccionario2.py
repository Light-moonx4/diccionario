coders={"1":{"id":1001243,
            "nombre":"jonathan",
            "apellido":"escorcia",
            "lvl_english":"A-1",
            "edad":20 
            },
        
       "2":{"id":1555421,
            "nombre":"zero",
            "apellido":"night",
            "lvl_english":"A-2",
            "edad":24
            },
       "3":{"id":215451121,
            "nombre":"solomon",
            "apellido":"kane",
            "lvl_english":"B-2",
            "edad":29
            },
       "4":{"id":65221211,
            "nombre":"cid",
            "apellido":"de la luz",
            "lvl_english":"C-1",
            "edad":25
            }
}

print(coders)
id = int(input("digite su numero de id:"))
nombre = input("digite un nombre: ")
apellido = input("digite un apellido:")
edad = int(input("digite su edad:"))
ingles = input("digite su nivel de ingles:")

#Nuevo coder

coders[4] = {"id":id,"nombre":nombre, "apellido": apellido,"edad": edad, "lvl_english": ingles}

print("imprimiendo luego de añadir otro coder\n")

print(coders)

print("Buscando el nombre de un coder especifico")

print(coders[4]["nombre"])

print("Buscando con el metodo get")

print(coders.get(1, "No encontrado"))



print("Buscando por numero de documento")

busqueda_id = 1048229298
coder_encontrado = None

for llave, datos in coders.items():
    if datos["id"] == busqueda_id:
        coder_encontrado = datos

print(coder_encontrado)
