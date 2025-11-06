from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.task_model import (
    add_TK, get_Nivel, get_Municipio, get_Tramite, get_Turnos , get_tk_by_id, update_TK, delet_tk, add_Municipio,update_TKPublic,
    add_TK_Public, get_Turno_id,update_TKAdmin ,update_DatosTurno
)
from controllers.auth import login_required

task_blueprint = Blueprint('tasks', __name__)
#Parte publica -----------------------------------------------------------------------------------------

@task_blueprint.route('/')
def index():
    
    Tikets = get_Turnos()
    # Contamos turnos por StatusTurno
    conteo_status = {}
    for t in Tikets:
        estado = t["StatusTurno"]
        conteo_status[estado] = conteo_status.get(estado, 0) + 1
    conteo_municipio = {}
    for t in Tikets:
        # intenta varias claves posibles según tu consulta
        mun = t.get("NombreMunicipio") or t.get("Municipio") or t.get("municipio") or t.get("idMunicipio")
        if mun is None:
            mun = "Desconocido"
        conteo_municipio[mun] = conteo_municipio.get(mun, 0) + 1

    # Los convertimos a listas para Chart.js
    labels = list(conteo_status.keys())
    valores = list(conteo_status.values())

    labels_mun = list(conteo_municipio.keys())
    valores_mun = list(conteo_municipio.values())

    total_turnos = len(Tikets)  # o sum(valores_mun)

    return render_template('Dashboar.html',  Tikets=Tikets , labels=labels, valores=valores, labels_mun=labels_mun, valores_mun=valores_mun, total_turnos=total_turnos)
# TICKETS PUBLICOS
@task_blueprint.route('/Public')
def index_Public():
    Tikets = get_Turnos()
    return render_template('IndexPublic.html',  Tikets=Tikets)

# ---REGISTRAR NUEVO TICKET PUBLICO---
@task_blueprint.route('/addTKPublic', methods=['GET', 'POST'])
def addTKP():
    if request.method == 'POST':
        inptCurp =request.form ["inptCurp"]
        inptNombre =request.form ["inptNombre"]
        inptPaterno =request.form ["inptPaterno"]
        inptMaterno =request.form ["inptMaterno"]
        inptTelefono =request.form ["inptTelefono"]
        inptCelular =request.form ["inptCelular"]
        inptCorreo =request.form ["inptCorreo"]
        selectNivel =request.form ["selectNivel"]
        selectMunicipio = request.form["selectMunicipio"]
        selectAsunto =request.form ["selectAsunto"]
        if not inptCurp:
            flash("El CURP es obligatorio", "error")
        if not inptNombre:
            flash("El Nombre es obligatorio", "error")
        if not inptPaterno:
             flash("El Apellido Paterno es obligatorio", "error")
        if not inptMaterno:
             flash("El Apellido Materno es obligatorio", "error")
        if not inptTelefono:
             flash("El Telefono es obligatorio", "error")
        if not inptCelular:
             flash("El Celular es obligatorio", "error")
        if not inptCorreo:
             flash("El Correo es obligatorio", "error")
        if selectNivel == "0":
             flash("El Nivel es obligatorio", "error")
        if selectMunicipio == "0":
             flash("El Municipio es obligatorio", "error")
        if selectAsunto == "0":
                flash("El Asunto es obligatorio", "error")
        else:
            turno_id= add_TK_Public(inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto)
            if turno_id:
               flash(f"¡Turno #{turno_id} generado exitosamente!", "success")
               return redirect(url_for('tasks.index'))
            else:
               flash("Error al generar el turno", "error")
               return redirect(url_for('tasks.addTK'))
    else:
        niveles = get_Nivel()
        municipio = get_Municipio()
        tramite = get_Tramite()
        return render_template('new_TicketSolicitudPublic.html', niveles=niveles, municipio=municipio , tramite=tramite)
    


@task_blueprint.route('/edittkPublic/<int:task_id>', methods=['GET', 'POST'])
def edittkPublic(task_id):
    if request.method == 'POST':
       Tunro = get_tk_by_id(task_id)
       if not Tunro:
         flash("Turno no encontrado", "error")
         return redirect(url_for('tasks.index_Public'))

       if request.method == 'POST':
        #NombreCompleto = request.form["inptNombreCompleto"]
        idUser = request.form ["inptIDUser"]
        inptCurp =request.form ["inptCurp"]
        inptNombre =request.form ["inptNombre"]
        inptPaterno =request.form ["inptPaterno"]
        inptMaterno =request.form ["inptMaterno"]
        inptTelefono =request.form ["inptTelefono"]
        inptCelular =request.form ["inptCelular"]
        inptCorreo =request.form ["inptCorreo"]
        selectNivel =request.form ["selectNivel"]
        selectMunicipio = request.form["selectMunicipio"]
        selectAsunto =request.form ["selectAsunto"]
        done = 1 if 'done' in request.form else 0
        update_TKPublic(idUser, inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto)
        flash("Datos del Turno actualizado correctamente", "success")
        return redirect(url_for('tasks.index_Public'))
    tk = get_tk_by_id(task_id) 
    niveles = get_Nivel()
    print(niveles)
    municipio = get_Municipio()
    tramite = get_Tramite()
    TurnoAsignado = get_Turno_id(task_id)
    return render_template('edit_TK.html', tk=tk,task_id=task_id , niveles=niveles, municipio=municipio , tramite=tramite, TurnoAsignado=TurnoAsignado)




#Parte privada Admin -----------------------------------------------------------------------------------

@task_blueprint.route('/Admin')
@login_required
def index_Admin():
    Tikets = get_Turnos()
    return render_template('index.html', Tikets=Tikets)



@task_blueprint.route('/municipios/add', methods=['POST'])
@login_required
def add_municipio():
    nombre = request.form["municipioName"]
    print(nombre)
    if not nombre:
        flash('El nombre del municipio es obligatorio', 'error')
        return redirect(url_for('tasks.index_Admin'))
    new_id = add_Municipio(nombre)
    if new_id:
        flash(f'Municipio "{nombre}" agregado (id: {new_id})', 'success')
    else:
        flash('Error al agregar el municipio', 'error')
    return redirect(url_for('tasks.index_Admin'))




# ---Aceptar  TICKET PUBLICO POR PARTE DEL ADMINISTRADOR ---

@task_blueprint.route('/addTKADMIN', methods=['GET', 'POST'])
@login_required
def addTKADMIN():
    if request.method == 'POST':
        NombreCompleto = request.form["inptNombreCompleto"]
        inptCurp =request.form ["inptCurp"]
        inptNombre =request.form ["inptNombre"]
        inptPaterno =request.form ["inptPaterno"]
        inptMaterno =request.form ["inptMaterno"]
        inptTelefono =request.form ["inptTelefono"]
        inptCelular =request.form ["inptCelular"]
        inptCorreo =request.form ["inptCorreo"]
        selectNivel =request.form ["selectNivel"]
        selectMunicipio = request.form["selectMunicipio"]
        selectAsunto =request.form ["selectAsunto"]
        if not NombreCompleto:
            flash("El Nombre es obligatorio", "error")
        if not inptCurp:
            flash("El CURP es obligatorio", "error")
        if not inptNombre:
            flash("El Nombre es obligatorio", "error")
        if not inptPaterno:
             flash("El Apellido Paterno es obligatorio", "error")
        if not inptMaterno:
             flash("El Apellido Materno es obligatorio", "error")
        if not inptTelefono:
             flash("El Telefono es obligatorio", "error")
        if not inptCelular:
             flash("El Celular es obligatorio", "error")
        if not inptCorreo:
             flash("El Correo es obligatorio", "error")
        if selectNivel == "0":
             flash("El Nivel es obligatorio", "error")
        if selectMunicipio == "0":
             flash("El Municipio es obligatorio", "error")
        if selectAsunto == "0":
                flash("El Asunto es obligatorio", "error")
        else:
            turno_id= add_TK(NombreCompleto, inptCurp, inptNombre, inptPaterno, inptMaterno, inptTelefono,inptCelular,inptCorreo, selectNivel, selectMunicipio, selectAsunto)
            if turno_id:
               flash(f"¡Turno #{turno_id} generado exitosamente!", "success")
               return redirect(url_for('tasks.index'))
            else:
               flash("Error al generar el turno", "error")
               return redirect(url_for('tasks.addTK'))
    else:
        niveles = get_Nivel()
        municipio = get_Municipio()
        tramite = get_Tramite()
        return render_template('new_Ticket.html', niveles=niveles, municipio=municipio , tramite=tramite)
        

#Edit Tutno TKAdmin
@task_blueprint.route('/edittkAdmin/<int:task_id>', methods=['GET', 'POST'])
@login_required
def edittkAdmin(task_id):
    if request.method == 'POST':
       username = session.get('UserName')
       Tunro = get_tk_by_id(task_id)
       if not Tunro:
         flash("Turno no encontrado", "error")
         return redirect(url_for('tasks.index_Admin'))
        

       if request.method == 'POST':
        #NombreCompleto = request.form["inptNombreCompleto"]
        idUser = request.form ["inptIDUser"]
        inptCurp =request.form ["inptCurp"]
        inptNombre =request.form ["inptNombre"]
        inptPaterno =request.form ["inptPaterno"]
        inptMaterno =request.form ["inptMaterno"]
        inptTelefono =request.form ["inptTelefono"]
        inptCelular =request.form ["inptCelular"]
        inptCorreo =request.form ["inptCorreo"]
        selectNivel =request.form ["selectNivel"]
        selectMunicipio = request.form["selectMunicipio"]
        selectAsunto =request.form ["selectAsunto"]
        done = 1 if 'done' in request.form else 0
        update_DatosTurno(selectMunicipio,selectAsunto,username,Tunro['idTruno'])
        print("Usuario en sesión:", selectNivel, selectMunicipio, selectAsunto, username)
        update_TKAdmin(idUser,
                       inptCurp,
                       inptNombre, 
                       inptPaterno, 
                       inptMaterno, 
                       inptTelefono,
                       inptCelular,
                       inptCorreo, 
                       selectNivel
                       )
        flash("Datos del Turno actualizado correctamente", "success")
        return redirect(url_for('tasks.index_Admin'))
    tk = get_tk_by_id(task_id) 
    niveles = get_Nivel()
    print(niveles)
    municipio = get_Municipio()
    tramite = get_Tramite()
    TurnoAsignado = get_Turno_id(task_id)
    


    return render_template('edit_TK.html', tk=tk,task_id=task_id , niveles=niveles, municipio=municipio , tramite=tramite, TurnoAsignado=TurnoAsignado)


# --- DELETE (Eliminar TK) ---
@task_blueprint.route('/deleteTK/<int:ID_TK>')
@login_required
def deleteTK(ID_TK):
    delet_tk(ID_TK)
    flash("Turno eliminada correctamente", "info")
    return redirect(url_for('tasks.index'))

# --- DELETE (Eliminar TK) ---
@task_blueprint.route('/deleteTPublic/<int:ID_TK>')
def deleteTKPublic(ID_TK):
    delet_tk(ID_TK)
    flash("Turno eliminada correctamente", "info")
    return redirect(url_for('tasks.index'))

