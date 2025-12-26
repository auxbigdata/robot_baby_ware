import psycopg2


def conexion_postgres():
    conexion = psycopg2.connect(
        host='10.1.1.4',
        port='5432',
        database='gamble',
        user='postgres', 
        password='gambleconsuerte' 
    )
    return conexion


def Consultar_ListaAbonados():
    miConexion = conexion_postgres()
    cur = miConexion.cursor()
    sql = """SELECT rcs.codigo_seguridad as codigo,
       COALESCE(cs.nombre_seguridad, 'CREAR PDV EN BABYWARE') AS abonado,
       CASE
           WHEN cs.codigo_seguridad IS NULL THEN 'NO_ENCONTRADO'
           ELSE 'ENCONTRADO'
       END AS estado
FROM registro_codigo_seguridad rcs
LEFT JOIN camaras_seguridad cs ON rcs.codigo_seguridad = cs.codigo_seguridad
WHERE rcs.fecha = now()::DATE and cs.fecha_fin is null and cs.estado_camara ='0' group by cs.nombre_seguridad,rcs.codigo_seguridad,cs.codigo_seguridad"""
    cur.execute(sql)
    data = cur.fetchall()
    return data


def update_registrosAbonados(abonado: str, codigo: str, bateria: float, tipo_actualizacion: str) -> str:
    miConexion = conexion_postgres()
    cur = miConexion.cursor()

    if tipo_actualizacion == 'exito':
        sql = f"UPDATE camaras_seguridad SET estado = '{bateria}', fecha_sys = now(), login ='Finalizado' WHERE fecha_fin is null and codigo_seguridad = '{codigo}'"
    elif tipo_actualizacion == 'error':
        sql = f"UPDATE camaras_seguridad SET estado = 'No encontrado', fecha_sys = now(), login ='Finalizado' WHERE fecha_fin is null and codigo_seguridad = '{codigo}'"
    elif tipo_actualizacion == 'fecha_sys':
        sql = f"UPDATE camaras_seguridad SET fecha_sys = now() WHERE fecha_fin is null and codigo_seguridad = '{codigo}'"
    else:
        raise ValueError("Tipo de actualización no válido")
    
    cur.execute(sql)
    miConexion.commit()
    cur.close()
    miConexion.close()
    
    if tipo_actualizacion == 'exito':
        print(f"✅  UPDATE EXITOSA CONEXION - ABONADO: {codigo} | {abonado}")
        return "REGISTRO_EXITOSO"
    elif tipo_actualizacion == 'error':
        print(f"✅  UPDATE ERROR CONEXION - ABONADO: {codigo} | {abonado}")
        return "ERROR_REGISTRO"
    elif tipo_actualizacion == 'fecha_sys':
        print(f"✅  UPDATE CAMBIO NUMERO SERIE - ABONADO: {codigo} | {abonado}")
        return "NOVEDAD_REGISTRO"