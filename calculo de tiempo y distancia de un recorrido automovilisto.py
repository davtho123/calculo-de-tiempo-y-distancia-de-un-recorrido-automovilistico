#Inicio del programa



#Título del Programa

print ("****************************************************************************")
print ("***********************************ATTT*************************************")
print ("Programa para calcular El tiempo y distancia de un recorrido automovilistico")
print ("******************************David A. Thompson P.**********************************")    
print ("***********************************************************************************")
print("")

#Establecer variables

velocidadLimite=0
velocidadAuto=0
Tiempo=0
Distancia=0
Tarifa=0
Multa=0

#Captura de valores

Tiempo=float(input("Ingrese el tiempo de recorrido del automovil:"))
print("")
Distancia=float(input("Ingrese la diatancia de recorrido del automovil:"))
print("")
elocidadLimite=float(input("Ingrese el limite de velocidad: "))
print("")
Tarifa=float(input("Ingrese la Tarifa de multa por exeso de velocidad:"))
print("")

#calculos y procesos

velocidadAuto= (Distancia/Tiempo)

if velocidadAuto>velocidadLimite:
    Multa= round((velocidadAuto-velocidadLimite)*Tarifa,2)
    print ("EL automovil a Roto las leyes de transito; EL monto a pagar es de",Multa)
    print("")

else:
    print("El Usuario no a roto las leyes de transito")

#Retorno de Resultados

#Fin del programa

print("")
print("")
print("Este programa a finalizado")