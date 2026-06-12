# Con "from" es una palabra reservada de Python 
#Sirve para importar algo especifico desde un módulo.

#EJEMPLO AISALDO:
# "from math import sqrt" Acá le decimos anda al modulo math y 
# traeme solamente sqrt

#IMPORT es una palabra reservada. Le dice al interprete: 
# "Carga este módulo en memoria"
#FLUJO: cuando python ve "from app imprt crear_app". 
# PASO 1: Busca una carpeta llamada: "app".
# PASO 2: Busca "app/__init__.py"   
# PASO 3: Ejecuta el archvivo: en este caso el de "crear_app".
# Todo lo que se ejecute queda cargado en MM.


#Qué es "app"? Es el nombre de un módulo o paquete. en el caso de
#nuestro codigo se convierte en un paquete de python porque tiene
# __init__.py(porque exactamente esto hace que sea un paquete?)


from app import crear_app




app = crear_app()


if __name__ == "__main__":
   
    app.run(debug=True)
    
    
    
    #Que es "crear_app" Es una funcion definida por nosostros, está dentro de: 
    #app/__init__.py
    # Con el OPERADOR DE " = " guardamos una referencia, 
    # no copia objetos, Apunta una variable a un objeto

    #Los parentesis significan ejecutar Funcion. Dentro de esa funcion
    # se crea un objeto Flask(COMO?) "app = Flask(__name__)".
    #Que es Flask es una clase viene de la libreria "flask" 
    # que se instala con "pip install flask".
    
    
    #Cuando ejecutamos Flask(__name__) python crea un OBJETO enorme
    # algo parecido a : app = {
    # rutas: [],
    # configuracion: {},
    # blueprints: [],
    # servidor: ...
    # }
    
    
    """ Qué devuelve crear_app()? al final tenemos "return app" Entonces
    devuelve el objeto Flask. 
    
    Y esta línea → "app=crear-app()" queda → app= <Flask objet>
    
    
    EXPLICAICON: "  if __name__ == "__main__": " . Acá __name__
    es una variable creada automaticamente por python.
    Existe en TODOS los archivos.
    
    Pregunta: ¿Este archivo es el que arrancó el programa? Si la respuesta
    es sí ejecuta lo de abajo → "app.run(debug=True)" → Acá arranca el Servidor.
    
    
    
    RECORDEMOS:  que es app? nuestro Objeto flask, creado anteriormente.
    ¿Qué es run()? Método de la clase Flask, viene de Flask, No de python.
    Queda escuchando en 127.0.0.1, puerto 5000 defecto
    
    
    (debug=true)→ Argumento nombrado, equivale a "debug = true".
 
   El modo debug reinicia automaticamente "equipos.py" Flask detecta 
   el cambio, reinicia, No necesitás cerrar y abrir.
 
 
    """