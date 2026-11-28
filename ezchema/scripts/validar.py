#!/usr/bin/env python3
"""Valida un proyecto de Ezchema (.json, formato v: 4). Uso: python3 validar.py proyecto.json"""
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
doc = d.get('doc', d); err = []
for k in ('nodes', 'cables'):
    if not isinstance(doc.get(k), list): err.append(f'falta {k}')
nodes = doc.get('nodes', []); ids = {n['id']: n for n in nodes}
if len(ids) != len(nodes): err.append('ids de nodo repetidos')
if doc.get('v') != 4: err.append('v debe ser 4')
if 'hostId' in doc: err.append('quita hostId')
for c in doc.get('cables', []):
    A, B = ids.get(c['a']['n']), ids.get(c['b']['n'])
    if not A or not B: err.append(f"cable {c['id']}: nodo inexistente"); continue
    if c['a']['s'] != 'out' or c['b']['s'] != 'in': err.append(f"cable {c['id']}: a debe ser out y b in")
    if not c['a']['i'] < len(A.get('outs', [])): err.append(f"cable {c['id']}: {A['id']} no tiene salida {c['a']['i']}")
    if not c['b']['i'] < len(B.get('ins', [])): err.append(f"cable {c['id']}: {B['id']} no tiene entrada {c['b']['i']}")
SEGUROS = set('€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ')
def malos(t): return sorted({ch for ch in str(t) if ord(ch) > 255 and ch not in SEGUROS})
for p in doc.get('pages', []):
    if p.get('orient') != 'v': err.append(f"hoja {p.get('id')}: orient no es v (bien solo si se pidió horizontal)")
for f in ('nombre', 'descripcion'):
    if malos(doc.get('project', {}).get(f, '')): err.append(f"project.{f}: caracteres no seguros {malos(doc['project'][f])}")
for n in nodes:
    if n.get('link') and ids.get(n['link'], {}).get('link3') != n['id']: err.append(f"{n['id']}: vínculo sin pareja")
    if n.get('aim') and n['aim'] not in ids: err.append(f"{n['id']}: aim apunta a un muro inexistente")
    for f in ('label', 'text', 'model', 'notes'):
        if malos(n.get(f, '')): err.append(f"{n.get('id')}.{f}: caracteres no seguros {malos(n[f])}")
    for f in ('id', 'key', 'cls', 't', 'x', 'y', 'label', 'ins', 'outs'):
        if f not in n: err.append(f"{n.get('id')}: falta {f}")
print('\n'.join(err) if err else 'OK')
sys.exit(1 if err else 0)
