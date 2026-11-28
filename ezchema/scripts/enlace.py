#!/usr/bin/env python3
"""Enlace que abre un proyecto .json directo en Ezchema (v0.44 o más nueva).

Uso:  python3 enlace.py proyecto.json [URL de Ezchema]
El proyecto viaja comprimido dentro del enlace (después de #p=); no se guarda en ningún servidor.
Se quitan la bitácora de versiones, hostId, imágenes de proyección (img3), el logo y los nodos de imagen.
"""
import json, zlib, base64, sys

APP_URL = 'https://hectorcruz.com.mx/app/esquema/'

def limpiar(d):
    d = d.get('doc', d)
    d = json.loads(json.dumps(d))
    d.pop('hostId', None); d['versions'] = []; d.pop('v3', None)
    if isinstance(d.get('project'), dict) and str(d['project'].get('logo', '')).startswith('data:'): d['project']['logo'] = ''
    d['nodes'] = [n for n in d.get('nodes', []) if not (n.get('cls') == 'image' and str(n.get('src', '')).startswith('data:'))]
    for n in d['nodes']:
        if n.pop('img3', None) is not None and n.get('src3') == 'imagen': n['src3'] = 'patron'
    return d

def enlace(doc, base=APP_URL):
    raw = json.dumps(limpiar(doc), ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base + '#p=z.' + base64.urlsafe_b64encode(c.compress(raw) + c.flush()).decode().rstrip('=')

if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    url = enlace(d, sys.argv[2] if len(sys.argv) > 2 else APP_URL)
    print(url)
    if len(url) > 8000: print(f'Aviso: el enlace mide {len(url)} caracteres; para mensajería conviene mandar el .json.', file=sys.stderr)
