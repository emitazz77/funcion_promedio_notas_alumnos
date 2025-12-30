#que son las func (def para iniciarlas) son aquellos bloques de cod
# reultilizables.... dan orden al codigo y puede resulitizarse ( y llamarse las veces queramos)
# y los parametros (lo que reciben las func) al principios
#argumentos aquellos que defino al llamarlas ( , )

#al ver q no me funciona una funcion demasiado larga... voy a probar otro camino...

#separandola en dos partes(separar el prob en dos partes)

#agregar valores diccionario

def datos_alumno():
    
  alumno={}

  alumno["nombre"]= input('Ingrese nombre ,')
  alumno["apellido"]= input('Ingrese apellido ,')
  alumno["curso"]= input('Ingrese curso ,')

  print('Ingrese notas..."fin" para cortar')
  alumno["notas"]=[]
  
  return datos_alumno

def alumno_promedio(datos_alumno):
    while True:
        if nota.lower()=='fin':
            break
        elif notas >= 6:
            alumno[notas].append(nota)
        elif notas <6:
            print('Alumno desaprobado...ingrese nueva nota')
        else notas <= 0:
            print('Error nota maliciosa xD')
    
    promedio= sum(notas)/len(notas)
    return f'El alumno {apellido},{nombre} tiene un promedio de {promedio}'

































