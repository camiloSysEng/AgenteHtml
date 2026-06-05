## Habilidad: Generacion de JavaScript

### Reglas para crear JavaScript:
- Usa `'use strict'` al inicio
- Usa `document.addEventListener('DOMContentLoaded', ...)` para esperar que cargue el DOM
- Usa const/let, evita var
- Incluye manejo de errores con try/catch
- Las funciones deben tener nombres descriptivos
- Comenta el codigo importante

### Ejemplo de estructura:

'use strict';

document.addEventListener('DOMContentLoaded', function() {
    // Inicializacion
    var elementos = document.querySelectorAll('.mi-clase');
    
    // Funciones
    function miFuncion(parametro) {
        try {
            // Logica aqui
            return resultado;
        } catch (error) {
            console.error('Error:', error);
        }
    }
    
    // Event listeners
    elementos.forEach(function(el) {
        el.addEventListener('click', function() {
            miFuncion(el);
        });
    });
});