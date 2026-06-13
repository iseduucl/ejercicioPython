# campeones

piso1 = {
    "101":"Juan Velez",
    "102":"Maria Soto"
}

piso2 = {
 "201":"Pedro Rojas",
 "202":"Ana Diaz"   
}

piso3 = {
    "301":"Carlos Perez",
    "302":"Claudia Torres"
}

piso4 = {
    "401":"Jose Gonzalez",
    "402":""
}

while True:
    print(f"Dueño departamento 202: {piso2['202']} ")

    piso3["302"] = "Juan Velez"

    print("Piso 3 actualizado")
    print(f"301: {piso3['301']}")
    print(f"302: {piso3['302']}")
    

    piso1["103"] = "Pedro Sanchez"

    print("Piso 1 actualizado")
    print(f"101: {piso1['101']}")
    print(f"102: {piso1['102']}")
    print(f"103: {piso1['103']}")

    del piso4["402"]

    print("Piso 4 actualizado")
    print(f"401: {piso4['401']}")

    print("Departamentos piso 2:")
    print(f"Departamento 201: {piso2['201']}")
    print(f"Departamento 202: {piso2['202']}")

    print(f"Cantidad de departamentos en piso 1: {len(piso1)}")

    print("Propietarios piso 3:")
    print(piso3['301'])
    print(piso3['302'])
    
    break