 document.getElementById('FormularioNewTK').addEventListener('submit', function(event) {
           
            var dvAlertaNC =document.getElementById('dvNombreCompleto');
             var inptCurp = document.getElementById("inptCurp");
            var dvCurp =document.getElementById('dvCurp');
             var inptNombre = document.getElementById("inptNombre");
            var dvNombre =document.getElementById('dvNombre');
             var inptPaterno = document.getElementById("inptPaterno");
            var dvPaterno =document.getElementById('dvPaterno');
             var inptMaterno = document.getElementById("inptMaterno");
            var dbMaterno =document.getElementById('dvMaterno');
             var inptTelefono = document.getElementById("inptTelefono");
            var dvTelefono =document.getElementById('dvTelefono');
             var inptCelular = document.getElementById("inptCelular");
            var dvCelular =document.getElementById('dvCelular');
             var inptCorreo = document.getElementById("inptCorreo");
            var dvCorreo =document.getElementById('dvCorreo');
            var selectNivel = document.getElementById("selectNivel");
            var dvSelectNivel =document.getElementById('dvSelectNivel');
            var selectMunicipio = document.getElementById("selectMunicipio");
            var dvSelectMunicipio =document.getElementById('dvSelectMunicipio');
            var selectAsunto = document.getElementById("selectAsunto");
            var dvSelectAsunto =document.getElementById('dvSelectAsunto');
             
            if(inptCurp.value.trim() === '') {
                dvCurp.classList.add('error')
                event.preventDefault();
            }else if(inptNombre.value.trim() === '') {
                dvNombre.classList.add('error')
                event.preventDefault();
            }else if(inptPaterno.value.trim() === '') {
                dvPaterno.classList.add('error')
                event.preventDefault();
            }else if(inptMaterno.value.trim() === '') {
                dvMaterno.classList.add('error')
                event.preventDefault();
            }else if(inptTelefono.value.trim() === '') {
                dvTelefono.classList.add('error')
                event.preventDefault();
            }else if(inptCelular.value.trim() === '') {
                dvCelular.classList.add('error')
                event.preventDefault();
            }else if(inptCorreo.value.trim() === '') {
                dvCorreo.classList.add('error')
                event.preventDefault();
            }else if(selectNivel.value === "0"){
                dvSelectNivel.classList.add('error');
                event.preventDefault();
            }else if(selectMunicipio.value === "0"){
                dvSelectMunicipio.classList.add('error');
                event.preventDefault();
            }else if(selectAsunto.value === "0"){
                dvSelectAsunto.classList.add('error');
                event.preventDefault();
            }
        });