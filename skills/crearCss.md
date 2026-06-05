## Habilidad: Generacion de CSS Profesional

### Reglas para crear CSS de alta calidad:

1. **Arquitectura y Organizacion:**
   - Usa metodologia BEM para nombres de clases (bloque__elemento--modificador)
   - Organiza el CSS en este orden: Variables → Reset → Base → Layout → Componentes → Utilidades → Responsive
   - Comenta cada seccion principal
   - Manten el CSS limpio y sin redundancias

2. **Diseño Moderno:**
   - Implementa Grid y Flexbox segun el caso de uso
   - Usa sombras sutiles (box-shadow) para profundidad
   - Incluye transiciones y animaciones suaves (0.3s ease)
   - Bordes redondeados en componentes (border-radius)
   - Efectos hover en botones y enlaces

3. **Colores y Temas:**
   - Define colores semanticos: --primary, --secondary, --success, --error, --warning
   - Colores para texto: --text-dark, --text-light, --text-muted
   - Colores de fondo: --bg-light, --bg-dark, --bg-card
   - Usa gradientes para headers o elementos destacados
   - Asegura contraste WCAG 2.1 (ratio minimo 4.5:1)

4. **Tipografia:**
   - Usa system fonts o Google Fonts (inter, poppins, roboto)
   - Define escala tipografica: 0.875rem, 1rem, 1.25rem, 2rem, 3rem
   - Ajusta line-height: 1.4 para textos, 1.2 para titulos
   - Espaciado consistente: margin y padding usando multiples de 8px

5. **Responsive Completo:**
   - Breakpoints estandar: 576px, 768px, 992px, 1200px
   - Mobile First o Desktop First segun proyecto
   - Imagenes fluidas: max-width: 100%; height: auto;
   - Menu hamburguesa para mobile
   - Grid responsivo: grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))

6. **Accesibilidad:**
   - Focus visible para navegacion por teclado
   - Alto contraste en textos importantes
   - No usar solo color para indicar estado
   - Soporte para prefers-reduced-motion

7. **Componentes Especificos:**
   - **Botones**: Normal, hover, active, disabled, sizes (sm, md, lg)
   - **Tarjetas**: Con sombra, hover effect, bordes, padding consistente
   - **Formularios**: Inputs con focus glow, labels claros, validacion visual
   - **Modales**: Centrado, scroll interno, backdrop blur
   - **Alertas**: Colores semanticos, iconos opcionales
   - **Navegacion**: Active state, dropdown, mobile menu

8. **Utilidades Reutilizables:**
   - .text-center, .text-right, .text-left
   - .mt-1, .mt-2, .mb-1, .p-1 (espaciado)
   - .d-flex, .d-grid, .d-none, .d-block
   - .shadow-sm, .shadow-md, .shadow-lg
   - .rounded-sm, .rounded, .rounded-lg, .rounded-full

### Ejemplo de estructura completa:

```css
/* ========================================
   1. VARIABLES Y TEMAS
   ======================================== */
:root {
    /* Colores principales */
    --primary: #3b82f6;
    --primary-dark: #2563eb;
    --secondary: #8b5cf6;
    --success: #10b981;
    --error: #ef4444;
    --warning: #f59e0b;
    
    /* Colores neutros */
    --gray-50: #f9fafb;
    --gray-100: #f3f4f6;
    --gray-200: #e5e7eb;
    --gray-300: #d1d5db;
    --gray-400: #9ca3af;
    --gray-500: #6b7280;
    --gray-600: #4b5563;
    --gray-700: #374151;
    --gray-800: #1f2937;
    --gray-900: #111827;
    
    /* Tipografia */
    --font-sans: system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    --font-mono: 'Courier New', monospace;
    
    /* Escala tipografica */
    --text-xs: 0.75rem;
    --text-sm: 0.875rem;
    --text-base: 1rem;
    --text-lg: 1.125rem;
    --text-xl: 1.25rem;
    --text-2xl: 1.5rem;
    --text-3xl: 1.875rem;
    --text-4xl: 2.25rem;
    
    /* Sombras */
    --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
    --shadow: 0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1);
    --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
    --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
    --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);
    
    /* Bordes */
    --radius-sm: 0.25rem;
    --radius: 0.5rem;
    --radius-lg: 0.75rem;
    --radius-xl: 1rem;
    --radius-full: 9999px;
    
    /* Transiciones */
    --transition: all 0.3s ease;
}

/* Dark mode */
@media (prefers-color-scheme: dark) {
    :root {
        --gray-50: #111827;
        --gray-100: #1f2937;
        --gray-900: #f9fafb;
    }
}

/* ========================================
   2. RESET MODERNO
   ======================================== */
*,
*::before,
*::after {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: var(--font-sans);
    font-size: var(--text-base);
    line-height: 1.5;
    color: var(--gray-700);
    background-color: var(--gray-50);
}

/* ========================================
   3. TIPOGRAFIA
   ======================================== */
h1, .h1 { font-size: var(--text-4xl); font-weight: 700; line-height: 1.2; }
h2, .h2 { font-size: var(--text-3xl); font-weight: 600; line-height: 1.3; }
h3, .h3 { font-size: var(--text-2xl); font-weight: 600; line-height: 1.4; }
h4, .h4 { font-size: var(--text-xl); font-weight: 500; line-height: 1.4; }

/* ========================================
   4. LAYOUT (GRID Y FLEXBOX)
   ======================================== */
.container {
    width: 100%;
    max-width: 1280px;
    margin: 0 auto;
    padding: 0 1rem;
}

.grid {
    display: grid;
    gap: 1.5rem;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
}

.flex {
    display: flex;
    gap: 1rem;
}

.flex-col {
    flex-direction: column;
}

.flex-between {
    justify-content: space-between;
    align-items: center;
}

/* ========================================
   5. COMPONENTES
   ======================================== */

/* Botones */
.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    padding: 0.625rem 1.25rem;
    font-weight: 500;
    text-decoration: none;
    border-radius: var(--radius);
    transition: var(--transition);
    cursor: pointer;
    border: none;
}

.btn-primary {
    background-color: var(--primary);
    color: white;
}

.btn-primary:hover {
    background-color: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

/* Tarjetas */
.card {
    background: white;
    border-radius: var(--radius-lg);
    padding: 1.5rem;
    box-shadow: var(--shadow);
    transition: var(--transition);
}

.card:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);
}

/* Formularios */
.input {
    width: 100%;
    padding: 0.75rem;
    border: 1px solid var(--gray-300);
    border-radius: var(--radius);
    transition: var(--transition);
}

.input:focus {
    outline: none;
    border-color: var(--primary);
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

/* ========================================
   6. UTILIDADES
   ======================================== */
.text-center { text-align: center; }
.text-primary { color: var(--primary); }
.mt-1 { margin-top: 0.5rem; }
.mt-2 { margin-top: 1rem; }
.mt-4 { margin-top: 2rem; }
.p-1 { padding: 0.5rem; }
.p-2 { padding: 1rem; }
.p-4 { padding: 2rem; }
.d-none { display: none; }
.shadow { box-shadow: var(--shadow); }
.rounded { border-radius: var(--radius); }

/* ========================================
   7. MEDIA QUERIES (RESPONSIVE)
   ======================================== */
/* Mobile */
@media (max-width: 640px) {
    .container {
        padding: 0 1rem;
    }
    
    .grid {
        grid-template-columns: 1fr;
        gap: 1rem;
    }
    
    h1 { font-size: var(--text-3xl); }
    h2 { font-size: var(--text-2xl); }
}

/* Tablet */
@media (min-width: 641px) and (max-width: 1024px) {
    .grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Desktop */
@media (min-width: 1025px) {
    .container {
        padding: 0 2rem;
    }
}

/* ========================================
   8. ANIMACIONES
   ======================================== */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.fade-in {
    animation: fadeIn 0.6s ease forwards;
}

/* ========================================
   9. ACCESIBILIDAD
   ======================================== */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}