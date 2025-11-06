from models.database import get_connection
# ----------------------------------------Parte Publica--------------------------------------------

#Creamos el tunro por la parte publica, le ponemos un status de pendiente
# para mostrar en la tabla, ahora un admin sera el que acepte el ticket 

def add_TK_Public(inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,
                  inptCelular, inptCorreo, selectNivel, selectMunicipio, selectAsunto):
    conn = get_connection()
    try:
        cursor = conn.cursor()

        # 1. Insertar datos del solicitante
        sql_datos = """
            INSERT INTO datossolicitante 
            (nombre, apMaterno, apPaterno, telefono, Celular, Correo, nivel, curp) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql_datos, (
            inptNombre,
            inptMaterno,
            inptPaterno,
            inptTelefono,
            inptCelular,
            inptCorreo,
            selectNivel,
            inptCurp
        ))
        id_datos = cursor.lastrowid
        print(f"ID de datos personales insertado: {id_datos}")

        # 2. Generar número de turno
        numTurno = GenerarTurno(selectMunicipio)

        # 3. Insertar turno
        sql_turno = """
            INSERT INTO turno 
            (idSolicitante, fechaSolicitud, idMunicipio, idTramite, numTurno, StatusTurno) 
            VALUES (%s, NOW(), %s, %s, %s, 'Pendiente')
        """
        cursor.execute(sql_turno, (
            id_datos,
            selectMunicipio,
            selectAsunto,
            numTurno
        ))
        id_Turno = cursor.lastrowid
        print(f"ID de turno insertado: {id_Turno}")

        conn.commit()

        # 4. Retornar ambos valores
        return {
            "idTurno": id_Turno,
            "numTurno": numTurno
        }

    except Exception as e:
        print(f"Error al insertar: {str(e)}")
        conn.rollback()
        return False

    finally:
        conn.close()



def GenerarTurno(idMunicipio):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        sql_turno = """
            SELECT numTurno
            FROM turno
            WHERE idMunicipio = %s
            ORDER BY idtruno DESC
            LIMIT 1;
        """
        cursor.execute(sql_turno, (idMunicipio,))
        resultado = cursor.fetchone()

        if resultado:
            numTurno = resultado[0]
            print(f"El último turno es: {numTurno}")
            return numTurno + 1
        else:
            print("No hay turnos previos, iniciando en 1.")
            return 1
    except Exception as e:
        print(f"Error al consultar: {str(e)}")
        return False
    finally:
        conn.close()


#Creamos el tunro por la parte publica, le ponemos un status de pendiente
# para mostrar en la tabla, ahora un admin sera el que acepte el ticket 
def add_TK(inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto ):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        
        # 1. Primero insertamos los datos personales y obtenemos su ID
        sql_datos = """
            insert into datossolicitante 
            (nombre,apMaterno,apPaterno , telefono,Celular,Correo,nivel,curp) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql_datos, (
            inptNombre,
            inptMaterno,
            inptPaterno,
            inptTelefono,
            inptCelular,
            inptCorreo,
            selectNivel,
            inptCurp
        ))
        
        # Obtenemos el ID del registro recién insertado
        id_datos = cursor.lastrowid
        print(f"ID de datos personales insertado: {id_datos}")
        # 2. Luego insertamos el turno con el ID de datos personales
        sql_turno = """
            insert into turno 
            (idSolicitante,fechaSolicitud ,idMunicipio,idTramite) 
            VALUES (%s, NOW(),%s,%s)
        """
        cursor.execute(sql_turno, (
            id_datos,
            selectMunicipio,
            selectAsunto
            ))
        id_Turno = cursor.lastrowid
        print(f"ID de turno insertado: {id_Turno}")
        conn.commit()
        return id_Turno
        
    except Exception as e:
        print(f"Error al insertar: {str(e)}")
        conn.rollback()
        return False
        
    finally:
        conn.close()

def get_Nivel():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select idNivel,nombreNivel from Nivel ")
    nivel = cursor.fetchall()
    conn.close()
    return nivel

def get_Municipio():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select idMunicipio, NombreMunicipio from municipios ")
    municipio = cursor.fetchall()
    conn.close()
    print(municipio)
    return municipio

def get_Tramite():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select idTramite , nombreTramite from tramite ")
    tramite = cursor.fetchall()
    conn.close()
    return tramite

def get_Turnos():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        select  tu.idTruno,d.nombre,d.curp,d.apMaterno,d.apPaterno,d.telefono,d.Celular,d.Correo,d.Nivel,fechaSolicitud, NombreCompleto,m.NombreMunicipio, t.nombreTramite ,t.idTramite, m.idMunicipio, id_Solicitante,tu.numTurno, tu.StatusTurno
        from turno tu 
        inner join tramite t on t.idTramite = tu.idTramite
        inner join municipios m on m.idMunicipio = tu.idMunicipio
        inner join datossolicitante d on d.id_Solicitante = tu.idSolicitante
        ORDER BY tu.idTruno DESC
    """)
    turnos = cursor.fetchall()
    conn.close()
    return turnos

def get_tk_by_id(idTK):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        select  tu.idTruno,d.nombre,d.curp,d.apMaterno,d.apPaterno,d.telefono,d.Celular,d.Correo,d.Nivel,fechaSolicitud, NombreCompleto,m.NombreMunicipio, t.nombreTramite ,t.idTramite, m.idMunicipio, id_Solicitante
        from turno tu 
        inner join tramite t on t.idTramite = tu.idTramite
        inner join municipios m on m.idMunicipio = tu.idMunicipio
        inner join datossolicitante d on d.id_Solicitante = tu.idSolicitante
        where tu.idTruno = %s
    """, (idTK,))
    tk = cursor.fetchone()
    conn.close()
    return tk

def update_TK(idUser, inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        # Actualizamos los datos del solicitante
        sql_datos = """
            UPDATE datossolicitante 
            SET nombre = %s, apMaterno = %s, apPaterno = %s, telefono = %s, Celular = %s, Correo = %s, nivel = %s, curp = %s
            WHERE id_Solicitante = %s
        """
        cursor.execute(sql_datos, (
            inptNombre,
            inptMaterno,
            inptPaterno,
            inptTelefono,
            inptCelular,
            inptCorreo,
            selectNivel,
            inptCurp,
            idUser
        ))
        
        conn.commit()
        return True
        
    except Exception as e:
        print(f"Error al actualizar: {str(e)}")
        conn.rollback()
        return False
        
    finally:
        conn.close()

def update_TKPublic(idUser, inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        # Actualizamos los datos del solicitante
        sql_datos = """
            UPDATE datossolicitante 
            SET nombre = %s, apMaterno = %s, apPaterno = %s, telefono = %s, Celular = %s, Correo = %s, nivel = %s, curp = %s
            WHERE id_Solicitante = %s
        """
        cursor.execute(sql_datos, (
            inptNombre,
            inptMaterno,
            inptPaterno,
            inptTelefono,
            inptCelular,
            inptCorreo,
            selectNivel,
            inptCurp,
            idUser
        ))
        
        conn.commit()
        return True
        
    except Exception as e:
        print(f"Error al actualizar: {str(e)}")
        conn.rollback()
        return False
        
    finally:
        conn.close()





def update_TKAdmin(idUser, inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono, inptCelular, inptCorreo,
                   selectNivel):
    conn = get_connection()
    try:
        cursor = conn.cursor()

        # 1) Actualizamos los datos del solicitante
        sql_datos = """
            UPDATE datossolicitante 
            SET nombre = %s,
                apMaterno = %s,
                apPaterno = %s,
                telefono = %s,
                Celular = %s,
                Correo = %s,
                nivel = %s,
                curp = %s
            WHERE id_Solicitante = %s
        """
        cursor.execute(sql_datos, (
            inptNombre,
            inptMaterno,
            inptPaterno,
            inptTelefono,
            inptCelular,
            inptCorreo,
            selectNivel,
            inptCurp,
            idUser
        ))
        
        conn.commit()
        return True

    except Exception as e:
        print(f"Error al actualizar: {str(e)}")
        conn.rollback()
        return False

    finally:
        conn.close()



def delet_tk(id_tk):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("delete from turno where idtruno = %s ", (id_tk,))
    conn.commit()
    conn.close()


def add_Municipio(nombre):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        sql_municipio = """
            insert into municipios (NombreMunicipio)  
            VALUES (%s)
        """
        cursor.execute(sql_municipio, (nombre,))
        new_id = cursor.lastrowid
        conn.commit()
        return new_id
    except Exception as e:
        print(f"Error al insertar municipio: {str(e)}")
        conn.rollback()
        return False
    finally:
        conn.close()



def get_Turno_id(numTurno):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT numTurno FROM TURNO WHERe IDTruno =  %s", (numTurno,))
    turno = cursor.fetchone()
    conn.close()
    return turno

def update_DatosTurno(idMunicipio, idTramite, nombreCompleto, id_Turno):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        sql = """
            UPDATE turno
            SET NombreCompleto = %s,
                idMunicipio = %s,
                idTramite = %s,
                StatusTurno = 'Resuelto'
            WHERE idTruno = %s
        """
        cursor.execute(sql, (nombreCompleto, idMunicipio, idTramite, id_Turno))
        conn.commit()
    except Exception as e:
        print(f"Error al actualizar turno: {e}")
        conn.rollback()
    finally:
        conn.close()