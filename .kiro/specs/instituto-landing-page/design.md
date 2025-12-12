# Design Document - Instituto Landing Page

## Overview

La landing page del Instituto Superior Tecnológico "Jaime Cerrón Palomino" será una aplicación web estática de una sola página (SPA) construida con HTML5, CSS3 y Bootstrap 5. El diseño implementará un enfoque mobile-first utilizando Flexbox para componentes lineales, CSS Grid para layouts complejos, y el sistema de grid de Bootstrap para la estructura responsive general.

La arquitectura será simple y directa: archivos HTML semánticos, hojas de estilo CSS organizadas por componentes, y recursos multimedia optimizados. No se requiere backend ni JavaScript complejo, solo validación básica de formularios y navegación suave.

## Architecture

### Estructura de Archivos

```
instituto-landing-page/
├── index.html
├── css/
│   ├── styles.css
│   └── responsive.css
├── images/
│   ├── hero-bg.jpg
│   ├── programa-web.jpg
│   ├── programa-agro.jpg
│   └── icons/
└── README.md
```

### Stack Tecnológico

- **HTML5**: Estructura semántica del contenido
- **CSS3**: Estilos personalizados, Flexbox y Grid
- **Bootstrap 5.3**: Framework CSS para componentes y grid responsive
- **Google Fonts**: Tipografías web (Poppins para títulos, Open Sans para cuerpo)

### Enfoque de Diseño

1. **Mobile-First**: Los estilos base son para móviles, con media queries para pantallas más grandes
2. **Progressive Enhancement**: Funcionalidad básica garantizada, mejoras visuales en navegadores modernos
3. **Semantic HTML**: Uso de etiquetas HTML5 apropiadas para mejorar SEO y accesibilidad

## Components and Interfaces

### 1. Header y Navegación

**Componente**: `<header>` con `<nav>`

- Navbar fijo en la parte superior (Bootstrap navbar)
- Logo del instituto (texto o imagen)
- Enlaces de navegación: Inicio, Programas, Contacto
- Menú hamburguesa en móvil (Bootstrap collapse)
- Transición suave al hacer scroll (smooth scroll con CSS)

**Clases Bootstrap**: `navbar`, `navbar-expand-lg`, `navbar-light`, `bg-light`, `fixed-top`

### 2. Hero Section

**Componente**: `<section id="hero">`

- Imagen de fondo con overlay oscuro para legibilidad
- Título principal (h1): Nombre del instituto
- Subtítulo/eslogan (h2)
- CTA principal: "Conoce Nuestros Programas" (botón Bootstrap)
- Implementado con Flexbox para centrado vertical y horizontal

**Estructura CSS**:
```css
#hero {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('...');
}
```

### 3. Sección de Programas

**Componente**: `<section id="programas">`

- Contenedor con dos tarjetas (cards de Bootstrap)
- Cada tarjeta incluye:
  - Imagen representativa
  - Título del programa (h3)
  - Descripción (párrafo de 100+ palabras)
  - Lista de beneficios (ul con iconos)
  - CTA: "Más Información" (botón)

**Layout**:
- Móvil: 1 columna (stack vertical)
- Tablet: 2 columnas (Bootstrap grid: `col-md-6`)
- Desktop: 2 columnas con mayor espaciado

**Clases Bootstrap**: `container`, `row`, `col-12`, `col-md-6`, `card`, `card-img-top`, `card-body`

### 4. Sección de Contacto

**Componente**: `<section id="contacto">`

- Formulario de contacto (Bootstrap form)
- Campos:
  - Nombre (input text, required)
  - Email (input email, required, pattern validation)
  - Teléfono (input tel, optional)
  - Mensaje (textarea, required)
  - Botón de envío (submit button)

- Información de contacto adicional:
  - Dirección física
  - Teléfono institucional
  - Email institucional
  - Iconos de redes sociales (opcional)

**Layout**: CSS Grid para organizar formulario e información de contacto lado a lado en desktop

**Validación HTML5**:
```html
<input type="email" required pattern="[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$">
```

### 5. Footer

**Componente**: `<footer>`

- Copyright del instituto
- Enlaces rápidos
- Información legal (opcional)
- Implementado con Flexbox para distribución horizontal

## Data Models

No se requieren modelos de datos complejos ya que es una página estática. Los datos están embebidos directamente en el HTML.

### Estructura de Contenido de Programa

```javascript
// Representación conceptual (no implementado en código)
{
  titulo: "Diseño y Programación Web",
  descripcion: "Texto descriptivo de 100+ palabras...",
  beneficios: [
    "Dominio de HTML5, CSS3 y JavaScript",
    "Desarrollo de aplicaciones web responsive",
    "Conocimiento de frameworks modernos"
  ],
  imagen: "images/programa-web.jpg",
  icono: "fa-code"
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Responsive Layout Consistency

*For any* viewport width, when the page is rendered, all content SHALL remain visible without horizontal scrolling and text SHALL remain readable (minimum 14px font size on mobile)

**Validates: Requirements 4.1, 4.2, 4.3, 4.5**

### Property 2: Navigation Link Correspondence

*For any* navigation link clicked, the page SHALL scroll to the corresponding section with the correct ID attribute matching the href anchor

**Validates: Requirements 6.2**

### Property 3: Form Field Validation

*For any* form submission attempt, if required fields are empty or email format is invalid, the browser SHALL prevent submission and display native validation messages

**Validates: Requirements 5.3, 5.4**

### Property 4: Semantic HTML Structure

*For any* page section, the HTML SHALL use appropriate semantic tags (header, nav, main, section, footer) and heading hierarchy SHALL follow logical order (h1 → h2 → h3) without skipping levels

**Validates: Requirements 7.1, 8.5**

### Property 5: Image Accessibility

*For any* image element in the page, the img tag SHALL include an alt attribute with descriptive text

**Validates: Requirements 8.1**

### Property 6: Keyboard Navigation

*For any* interactive element (links, buttons, form inputs), the element SHALL be reachable via Tab key navigation and SHALL display a visible focus indicator

**Validates: Requirements 8.3, 8.4**

### Property 7: Color Contrast Compliance

*For any* text element, the contrast ratio between text color and background color SHALL meet or exceed 4.5:1 for normal text and 3:1 for large text (18pt+)

**Validates: Requirements 8.2**

### Property 8: Program Information Completeness

*For any* program card (Diseño y Programación Web or Producción Agropecuaria), the card SHALL contain a title, description of at least 100 words, at least 3 benefits listed, a relevant image, and a CTA button

**Validates: Requirements 2.1, 2.2, 2.3, 2.4, 2.5, 3.1, 3.2, 3.3, 3.4, 3.5**

### Property 9: Hero Section Visibility

*For any* page load, the hero section SHALL display within the initial viewport, contain the institute name (h1), a descriptive tagline (h2), a background image, and at least one visible CTA button

**Validates: Requirements 1.1, 1.3**

### Property 10: Mobile Menu Functionality

*For any* viewport width below 768px, when the hamburger menu icon is clicked, the navigation menu SHALL expand to show all navigation links, and SHALL collapse when a link is clicked or when clicking outside the menu

**Validates: Requirements 6.3, 6.4**

## Error Handling

### Validación de Formulario

- **Campos vacíos**: HTML5 `required` attribute muestra mensaje nativo del navegador
- **Email inválido**: HTML5 `type="email"` y `pattern` attribute validan formato
- **Mensajes de error**: Usar `:invalid` pseudo-class en CSS para estilizar campos con errores

```css
input:invalid {
  border-color: #dc3545;
}

input:valid {
  border-color: #28a745;
}
```

### Imágenes No Disponibles

- Usar atributo `alt` descriptivo para mostrar texto alternativo
- Considerar placeholder con CSS si la imagen no carga:

```css
img {
  background-color: #f0f0f0;
  min-height: 200px;
}
```

### Navegación

- Si JavaScript está deshabilitado, los enlaces anchor (#) funcionarán con scroll nativo del navegador
- Fallback para navegadores sin soporte de `scroll-behavior: smooth`

## Testing Strategy

### Unit Testing

Dado que es una página estática sin lógica de negocio compleja, el testing se enfocará en:

1. **Validación HTML**: Usar W3C Markup Validation Service
2. **Validación CSS**: Usar W3C CSS Validation Service
3. **Testing Manual**: Verificar funcionalidad en diferentes navegadores

### Property-Based Testing

Para esta landing page estática, implementaremos property-based testing usando **Playwright** con **@fast-check/ava** (para JavaScript/TypeScript) para validar las propiedades de correctness.

**Framework seleccionado**: Playwright + fast-check
**Configuración**: Mínimo 100 iteraciones por propiedad

Cada test de propiedad debe:
- Estar etiquetado con el formato: `**Feature: instituto-landing-page, Property {number}: {property_text}**`
- Ejecutarse en múltiples viewports generados aleatoriamente
- Validar el comportamiento en diferentes estados del DOM

### Testing de Accesibilidad

- **Herramienta**: axe-core con Playwright
- **Validaciones**:
  - Contraste de colores
  - Atributos ARIA
  - Estructura de encabezados
  - Navegación por teclado

### Testing Responsive

- **Viewports a probar**:
  - Móvil: 375px, 414px (iPhone)
  - Tablet: 768px, 1024px (iPad)
  - Desktop: 1280px, 1920px

### Testing Cross-Browser

- Chrome (último)
- Firefox (último)
- Safari (último)
- Edge (último)

### Estrategia de Testing Visual

- **Herramienta**: Playwright screenshots
- Capturar screenshots en diferentes viewports
- Comparación visual para detectar regresiones

## Implementation Notes

### Paleta de Colores Sugerida

```css
:root {
  --primary-color: #2c3e50;      /* Azul oscuro profesional */
  --secondary-color: #3498db;    /* Azul brillante */
  --accent-color: #e74c3c;       /* Rojo para CTAs */
  --text-dark: #333333;
  --text-light: #ffffff;
  --bg-light: #f8f9fa;
  --success-color: #27ae60;      /* Verde para agropecuaria */
}
```

### Tipografía

```css
body {
  font-family: 'Open Sans', sans-serif;
  font-size: 16px;
  line-height: 1.6;
}

h1, h2, h3, h4, h5, h6 {
  font-family: 'Poppins', sans-serif;
  font-weight: 600;
}
```

### Breakpoints

```css
/* Mobile first - base styles for mobile */

/* Tablet */
@media (min-width: 768px) { }

/* Desktop */
@media (min-width: 1024px) { }

/* Large Desktop */
@media (min-width: 1280px) { }
```

### Optimización de Rendimiento

1. **Imágenes**:
   - Formato WebP con fallback a JPG
   - Tamaño máximo: 1920px ancho
   - Compresión: 80% calidad
   - Lazy loading: `loading="lazy"` attribute

2. **CSS**:
   - Minificar en producción
   - Usar CDN para Bootstrap

3. **Fonts**:
   - Usar `font-display: swap` para evitar FOIT
   - Cargar solo los pesos necesarios

### Accesibilidad Adicional

- `lang="es"` en el tag `<html>`
- `<meta name="viewport" content="width=device-width, initial-scale=1.0">`
- Skip to main content link para lectores de pantalla
- Roles ARIA donde sea apropiado (`role="navigation"`, `role="main"`)
