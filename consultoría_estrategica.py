import os , time
os.system("cls")

proyecto_estrategico = 0
proyecto_tactico = 0

try:
    
    cantidad_proyecto = int(input("Ingrese cantidad de proyectos que desea registrar: \n"))
    
    while cantidad_proyecto <= 0:
        print("Cantidad invalida. Ingrese un numero entero positivo")
        cantidad_proyecto = int(input("Ingrese cantidad de proyectos deseados: \n"))
        
    for x in range (cantidad_proyecto):
        codigo_proyecto = ""
        while len(codigo_proyecto) < 6 or " " in codigo_proyecto: 
            
            codigo_proyecto = input("Ingrese el codigo de su proyecto:")
            if len(codigo_proyecto) < 6 or " " in codigo_proyecto: 
                print("El proyecto debe de almenos contener 6 caracteres, sin espacios")        
        presupuesto_proyecto = int(input("Ingrese el presupuesto de su proyecto: (SIN PUNTOS) \n"))
        
        while presupuesto_proyecto <= 0:
            print("Error presupuestario! Ingresa un número entero positivo para el presupuesto")
            presupuesto_proyecto = int(input("Ingrese el presupuesto de su proyecto: \n"))
            
        if presupuesto_proyecto > 80000:
            proyecto_estrategico = proyecto_estrategico + 1
        elif presupuesto_proyecto <= 80:
            proyecto_tactico = proyecto_tactico + 1
            
    time.sleep(1)
    print(f"\t \t RESUMEN")
    time.sleep(1)
    print(f"Cantidad de projectos: {cantidad_proyecto}")
    time.sleep(1)
    print(f" La empresa cuenta con {proyecto_estrategico} Proyectos estrategicos y con {proyecto_tactico} Proyectos tacticos. ¡Ejecución autorizada!")
    
    
    
    
    
except:
    print("Datos ingresados deben de ser números.")