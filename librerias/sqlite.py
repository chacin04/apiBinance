import sqlite3
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    con = sqlite3.connect("db.sqlite")
    cur = con.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS infoMarket (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_orden INTEGER,
                    fecha TEXT,
                    hora TEXT,
                    precio REAL,
                    precio_moneda REAL,
                    accion TEXT,
                    simbolo TEXT,
                    cantidad REAL,
                    timestamp INTEGER
                );""")

    con.commit()
    logger.info("✅ Tabla 'infoMarket' creada/verificada correctamente")
    
    # Verificar que la tabla se creó
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='infoMarket';")
    if cur.fetchone():
        logger.info("✅ Tabla existe en la base de datos")
    
    con.close()
    
except Exception as e:
    logger.error(f"❌ Error creando tabla: {e}")

def insertar_orden(accion, simbolo, precio, cantidad, id_orden=None):
    """
    Inserta una orden en la base de datos
    
    Args:
        accion: "BUY" o "SELL"
        simbolo: Símbolo de trading (ej: "BNBUSDT")
        precio: Precio de ejecución
        cantidad: Cantidad negociada
        id_orden: ID de la orden en Binance (opcional)
    """
    try:
        con = sqlite3.connect("db.sqlite")
        cur = con.cursor()
        
        ahora = datetime.now()
        fecha = ahora.strftime("%Y-%m-%d")
        hora = ahora.strftime("%H:%M:%S")
        timestamp = int(ahora.timestamp() * 1000)  # Timestamp en milisegundos
        
        # Calcular precio_moneda (total en moneda quote)
        precio_moneda = precio * cantidad
        
        cur.execute("""INSERT INTO infoMarket 
                    (id_orden, fecha, hora, precio, precio_moneda, accion, simbolo, cantidad, timestamp)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (id_orden, fecha, hora, precio, precio_moneda, accion, simbolo, cantidad, timestamp))
        
        con.commit()
        id_insertado = cur.lastrowid
        logger.info(f"✅ Orden {accion} insertada con ID: {id_insertado}")
        
        con.close()
        return id_insertado
        
    except Exception as e:
        logger.error(f"❌ Error insertando orden: {e}")
        return None

def obtener_ordenes_recientes(limite=10):
    """Obtiene las órdenes más recientes"""
    try:
        con = sqlite3.connect("db.sqlite")
        cur = con.cursor()
        
        cur.execute("""SELECT * FROM infoMarket 
                    ORDER BY timestamp DESC 
                    LIMIT ?""", (limite,))
        

        # Obtener nombres de columnas
        column_names = [description[0] for description in cur.description]
        
        # Convertir a lista de diccionarios
        ordenes = []
        for row in cur.fetchall():
            orden_dict = dict(zip(column_names, row))
            ordenes.append(orden_dict)
        
        con.close()
        
        return ordenes
        
    except Exception as e:
        logger.error(f"❌ Error obteniendo órdenes: {e}")
        return []


def eliminar_ordenes():
    try:
        con = sqlite3.connect("db.sqlite")
        cur = con.cursor()
        
        cur.execute("DELETE FROM infoMarket")
        con.commit()
        # logger.info("✅ Ordenes eliminadas")
        
        con.close()
        return True
        
    except Exception as e:
        logger.error(f"❌ Error eliminando órdenes: {e}")
        return None