import re

# Read the HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

print('=== HTML STRUCTURE VALIDATION ===')

# Check for semantic HTML5 elements
semantic_elements = ['header', 'nav', 'main', 'section', 'footer']
for element in semantic_elements:
    if f'<{element}' in html_content:
        print(f'✓ {element} element found')
    else:
        print(f'✗ {element} element missing')

print('\n=== ACCESSIBILITY VALIDATION ===')

# Check for lang attribute
if 'lang="es"' in html_content:
    print('✓ lang="es" attribute found')
else:
    print('✗ lang attribute missing or incorrect')

# Check for alt attributes on images
img_tags = re.findall(r'<img[^>]*>', html_content)
missing_alt = []
for img in img_tags:
    if 'alt=' not in img:
        missing_alt.append(img)

if not missing_alt:
    print('✓ All images have alt attributes')
else:
    print(f'✗ {len(missing_alt)} images missing alt attributes')

# Check heading hierarchy
headings = re.findall(r'<h([1-6])[^>]*>', html_content)
heading_levels = [int(h) for h in headings]
print(f'✓ Heading hierarchy: {heading_levels}')

# Check for skip link
if 'skip-link' in html_content:
    print('✓ Skip link for accessibility found')
else:
    print('✗ Skip link missing')

print('\n=== FORM VALIDATION ===')

# Check for required form fields
required_fields = re.findall(r'<input[^>]*required[^>]*>', html_content) + re.findall(r'<textarea[^>]*required[^>]*>', html_content)
print(f'✓ {len(required_fields)} required form fields found')

# Check for email validation
if 'type="email"' in html_content and 'pattern=' in html_content:
    print('✓ Email validation implemented')
else:
    print('✗ Email validation missing')

print('\n=== NAVIGATION VALIDATION ===')

# Check for navigation links
nav_links = re.findall(r'href="#([^"]+)"', html_content)
sections_with_ids = re.findall(r'id="([^"]+)"', html_content)

nav_sections = [link for link in nav_links if link in ['hero', 'programas', 'contacto']]
print(f'✓ Navigation links found: {nav_sections}')

# Check if all nav links have corresponding sections
for link in nav_sections:
    if link in sections_with_ids:
        print(f'✓ Section #{link} exists')
    else:
        print(f'✗ Section #{link} missing')

print('\n=== BOOTSTRAP INTEGRATION ===')

# Check for Bootstrap CDN
if 'bootstrap@5.3' in html_content:
    print('✓ Bootstrap 5.3 CDN found')
else:
    print('✗ Bootstrap CDN missing or incorrect version')

# Check for Bootstrap classes
bootstrap_classes = ['navbar', 'container', 'row', 'col-', 'card', 'btn', 'form-control']
for cls in bootstrap_classes:
    if cls in html_content:
        print(f'✓ Bootstrap class "{cls}" used')
    else:
        print(f'✗ Bootstrap class "{cls}" not found')

print('\n=== PROGRAM INFORMATION VALIDATION ===')

# Check for both programs
programs = ['Diseño y Programación Web', 'Producción Agropecuaria']
for program in programs:
    if program in html_content:
        print(f'✓ Program "{program}" found')
    else:
        print(f'✗ Program "{program}" missing')

# Check for program images
program_images = ['programa-web.jpg', 'programa-agro.jpg']
for img in program_images:
    if img in html_content:
        print(f'✓ Program image "{img}" referenced')
    else:
        print(f'✗ Program image "{img}" missing')

print('\n=== PERFORMANCE OPTIMIZATIONS ===')

# Check for lazy loading
if 'loading="lazy"' in html_content:
    print('✓ Lazy loading implemented')
else:
    print('✗ Lazy loading missing')

# Check for font optimization
if 'display=swap' in html_content:
    print('✓ Font display swap optimization found')
else:
    print('✗ Font display swap missing')

print('\n=== VALIDATION COMPLETE ===')