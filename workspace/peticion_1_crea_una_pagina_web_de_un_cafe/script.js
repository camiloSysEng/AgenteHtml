'use strict';

document.addEventListener('DOMContentLoaded', function() {
    // Reserva
    function reservar() {
        try {
            var nombre = document.getElementById('nombre').value;
            var email = document.getElementById('email').value;
            var telefono = document.getElementById('telefono').value;

            if (!nombre || !email || !telefono) {
                throw new Error('Por favor, complete todos los campos.');
            }

            alert('Su reserva ha sido realizada con éxito. Gracias por confiar en nosotros.');

            // Limpiar campos
            document.getElementById('nombre').value = '';
            document.getElementById('email').value = '';
            document.getElementById('telefono').value = '';

            return false;
        } catch (error) {
            console.error('Error:', error);
            alert('Ocurrió un error al reservar. Por favor, inténtelo nuevamente.');
            return false;
        }
    }
});