## Habilidad: Integracion completa de JavaScript con HTML

### Reglas importantes:
1. TODAS las funciones que los botones del HTML van a llamar DEBEN ser globales
2. Para hacer una funcion global, asignala a window: window.miFuncion = function() {...}
3. El HTML debe tener botones con onclick="miFuncion()"
4. Nunca asumas que el usuario conectara las funciones manualmente
5. Genera SIEMPRE el HTML completo con los onclick correspondientes