# Si se pasan a links de afiliado, cambiar la línea "no cobramos comisión".
# Uso: python generar.py  (lee productos.json y escribe index.html)
import json, datetime
from html import escape as e
P = sorted(json.load(open('productos.json', encoding='utf-8')), key=lambda p: (p['ancho'], p['precio']))
assert P and len({p['link'] for p in P}) == len(P), 'faltan productos o hay links repetidos'
for p in P:
    assert p['link'].startswith('https://') and min(p['ancho'], p['alto'], p['profundidad'], p['cajones'], p['precio']) > 0, p['nombre']
pesos = lambda n: '$ ' + f'{n:,}'.replace(',', '.')
fecha = lambda f: datetime.date.fromisoformat(f).strftime('%d/%m/%Y')
metros = lambda cm: f'{cm / 100:.2f}'.replace('.', ',') + ' m'
RANGOS = [(0, 60, 'Cajoneras angostas: hasta 60 cm de ancho'), (60, 90, 'Cajoneras medianas: de 61 a 90 cm de ancho'),
          (90, 130, 'Cajoneras anchas: de 91 a 130 cm de ancho'), (130, 9999, 'Cajoneras muy anchas: más de 130 cm')]
filas = ''.join(f"<tr><td>{metros(p['ancho'])}<td>{e(p['nombre'])} ({e(p['marca'])})<td>{p['ancho']} × {p['alto']} × {p['profundidad']} cm<td>{p['cajones']}<td>{pesos(p['precio'])} al {fecha(p['fecha'])}<td>{e(p['tipo_precio'])}<td><a href=\"{e(p['link'])}\">Ver en {e(p['tienda'])}</a></tr>\n" for p in P)
fichas = ''
for desde, hasta, titulo in RANGOS:
    grupo = [p for p in P if desde < p['ancho'] <= hasta]
    if grupo: fichas += f'<h2>{titulo}</h2>\n'
    for p in grupo:
        fichas += f"""<article>
<h3>{e(p['nombre'])} ({e(p['marca'])})</h3>
<p><b>{pesos(p['precio'])}</b> <small>Precio al {fecha(p['fecha'])}. Puede haber cambiado.</small></p>
<p>Entra en una pared libre de {metros(p['ancho'])} o más. Mide {p['ancho']} cm de ancho, {p['alto']} cm de alto y {p['profundidad']} cm de profundidad. {'Es de ' + e(p['material']) + ' y tiene' if p['material'] else 'Tiene'} {p['cajones']} cajones. {e(p['detalle'])}</p>
<p>Comprar en {e(p['tienda'])}: <a href="{e(p['link'])}">{e(p['link'])}</a></p>
</article>
"""
html = f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Qué cajonera entra según el ancho de tu pared: medidas y precios en Argentina</title>
<meta name="description" content="Cajoneras y cómodas ordenadas por ancho, con medidas, cantidad de cajones, precio con fecha y link de compra en Argentina.">
<link rel="canonical" href="https://aaolivera.github.io/cajoneras-prueba/">
<style>
body {{ max-width:860px; margin:auto; padding:20px; font:16px/1.55 system-ui,sans-serif; color:#1d2430; }}
a {{ color:#0b6b57; overflow-wrap:anywhere; }} small {{ color:#5b6472; }}
.tabla {{ overflow-x:auto; }} table {{ border-collapse:collapse; width:100%; }} th,td {{ padding:8px; border-bottom:1px solid #dfe3e8; text-align:left; }}
</style>
</head>
<body>
<h1>Qué cajonera entra según el ancho de tu pared</h1>
<p>Cajoneras y cómodas a la venta en Argentina, ordenadas de la más angosta a la más ancha, con sus medidas, el precio con fecha y el link para comprarlas.</p>
<div class="tabla"><table>
<tr><th>Pared mínima<th>Cajonera<th>Ancho × alto × profundidad<th>Cajones<th>Precio<th>Tipo de precio<th>Link</tr>
{filas}</table></div>
<p><small>"Publicado" es el precio que muestra la tienda, sin descuentos por medio de pago. "Efectivo o transferencia" es el que cobra pagando así; en cuotas cuesta más.</small></p>
<h2>Cómo medir antes de comprar</h2>
<ul>
<li>Medí el ancho libre a la altura del zócalo, que suele quitar unos centímetros.</li>
<li>Fijate que no tape enchufes ni choque con la puerta.</li>
<li>Dejá lugar adelante para abrir los cajones y pararte: a la profundidad del mueble hay que sumarle la del cajón abierto.</li>
</ul>
{fichas}<h2>De dónde salen estos datos</h2>
<ul>
<li>El precio y las medidas de cada cajonera se tomaron de su publicación en la tienda, en la fecha que figura al lado del precio.</li>
<li>Es una selección, no todo el mercado: elegimos modelos de distintos anchos que tuvieran las medidas completas y estuvieran a la venta.</li>
<li>No probamos los muebles. Antes de comprar, confirmá precio, medidas y envío en la tienda.</li>
<li>Los links son comunes: no cobramos comisión por ellos.</li>
</ul>
<footer><p><small>Cada link lleva a la tienda que vende el producto. Sitio independiente, sin relación con las tiendas. Muchas hacen descuento por efectivo o transferencia.</small></p></footer>
</body>
</html>
"""
open('index.html', 'w', encoding='utf-8', newline='\n').write(html)
print(len(P), 'productos')
