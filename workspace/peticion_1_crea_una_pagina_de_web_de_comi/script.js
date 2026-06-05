'use strict';

document.addEventListener('DOMContentLoaded', function() {
    var comidas = [
        { id: 'nuggets', nombre: 'Nuggets de Pollo', precio: 5.99 },
        { id: 'chicken-fries', nombre: 'Fritas de Pollo', precio: 6.99 }
        // más comidas...
    ];

    function verDetalle(id) {
        var comida = comidas.find(function(c) { return c.id === id; });
        alert('Detalle del producto: ' + comida.nombre + '\nPrecio: $' + comida.precio);
    }

    function enviarFormulario(event) {
        event.preventDefault();
        var nombre = document.getElementById('nombre').value;
        var email = document.getElementById('email').value;
        var telefono = document.getElementById('telefono').value;

        alert('Nombre: ' + nombre +
              '\nEmail: ' + email +
              '\nTeléfono: ' + telefono);
    }
});