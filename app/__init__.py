from flask import Flask
from config import configuraciones


def crear_app(entorno="default"):
    app = Flask(__name__)
    app.config.from_object(configuraciones[entorno])

    from app.repositorio.conexion import inicializar_db
    inicializar_db(app)

    from app.rutas.principal import bp_principal
    from app.rutas.equipos import bp_equipos
    from app.rutas.operadores import bp_operadores
    from app.rutas.recorridas import bp_recorridas

    app.register_blueprint(bp_principal)
    app.register_blueprint(bp_equipos, url_prefix="/equipos")
    app.register_blueprint(bp_operadores, url_prefix="/operadores")
    app.register_blueprint(bp_recorridas, url_prefix="/recorridas")

    return app


"""

LINEA 1: " from flask import Flask" recordemos, Flask es una clase
una clase común del objeto python, para simplificar el desarrollo web.
sabemos que Flask internamente crea miles de lineas de codigo 


Cuando hacemos por ej:  app = Flask(__nombre__) estamos
creando un objeto de esa clase. Como crear un Strcut algo asi creo.

LINEA 2: "from config import configuraciones" 
¿Qué es connfig ? config.py Python lo encuentra porque 
está en la raís del proyecto

¿QUE ES CONFIGURACIONES? En el archio POR EJEMPLO: 
 configuraciones = {
    "desarrollo": DesarrolloConfig,
    "pruebas": PruebasConfig,
    "produccion": ProduccionConfig,
    "default": DesarrolloConfig
} GUARDA CLASES

LINEA 5: "def crear_app(entorno="default"):"
"def" palabra reservada sirve para definir funciones. 
"entorno" es un PARAMETRO → Recibe informacion desde afuera.
EJEMPLO: crear_app("produccion") → entorno = "produccion"

Que significa el = default si no envian nada  python usa entorno = "default."

LINEA 6: app = Flask(__name__)
¿PORQUÉ Flask necesita esto? porque usa informacion para encontrar 
templates/static  y otros recursos
encontes Flask necesita saber ¿Dónde estoy dentro del proytecto? entonces
Flask(__name__) le da esa referencia.


LINEA 7: "app.config.from_object(configuraciones[entorno])"

APP.CONFIG: Es un diccionario especial de Flask app.config = {}
Ahí Flask GUARDA CONFIGURACIONES: 
DATABASE 
SECRET_KEY
DEBUG
TEESTING


FROM_OBJECT(): Método de Flask. Lee todos los atributos de una clase.
EJemplo: class Config: 
   DATABASE = "enerrio.db"
   DEBUG = True.
   Flask toma esos valores y hace 
   app.config["DATABASE"] = "enerrio.db"
   app.CONFIG["DEBUG"]= True
   
LINEA 9: " from app.repositorio.conexion import inicializar_db "
inicializar_db() desde → app/repositorio/conexion.py.


LINEA 10: inicializar_db (app) Acá ocurre algo IMPORTANTE se ejecuta
conexion.py, dentro de esa funcion la carpeta recursos, si no existe
crea la base "SQLite", si no existen, crea tablas,
EJECUTA: 
   CREATE TABLE operador
   CREATE TABLE equipo
   CREATE TABLE recorrida
   CREATE TABLE inspeccion
   
   
   
LINEA 12 a 15:     
"from app.rutas.principal import bp_principal
from app.rutas.equipos import bp_equipos
from app.rutas.operadores import bp_operadores
from app.rutas.recorridas import bp_recorridas"

QUE ES bp: Convencion, Significa: Blueprint → esto es una especie
de mini aplicación Flaks.Sin esto tendría muchos POR EJ: 
@app.route("/") todo en un archivo ENORME

Con blueprints:  cada tema queda separado: 
"principal.py
equipos.py
operadores.py
recorridas.py" más profesional


LINEA 17: app.register_blueprint(bp_princial)
registe_blueprint(): Método de Flask "Agregar este conjunto de rutas a la aplicacion". 


url_prefix: 
AGREGA AUTOMATICAMENTE /equipos deante de todas las rutas.


equipos.py: @bp_equipos.route("/")

"""