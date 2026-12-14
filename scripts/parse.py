import re

TIPOS = {'ja', 'clasico', 'original', 'en', 'spidey'}
NO_IMPRIMIBLE = {'spidey'}  # personajes con derechos de autor: solo en la app


def parse(path):
    """Lee un archivo de cuentos.

    Cabecera: === id | semana | dia | momento | tipo | titulo | tema | fuente
    semana 0 = no se ubica por semana; su fecha se asigna en cuentos/ajustes.json.
    Bloques opcionales al final del cuento, en cualquier orden:
      '@@ Para papá'            → notas para el adulto (una por línea).
      '@@ Español | <título>'   → versión en español latinoamericano de un cuento en inglés
                                   (párrafos separados por línea en blanco).
    """
    out = []
    for block in open(path, encoding='utf-8').read().split('=== ')[1:]:
        head, body = block.split('\n', 1)
        f = [x.strip() for x in head.split('|')]
        assert f[4] in TIPOS, f'tipo desconocido {f[4]} en {f[0]}'
        nota, es = [], None
        partes = body.split('\n@@ ')
        body = partes[0]
        for extra in partes[1:]:
            cab, _, resto = extra.partition('\n')
            if cab.strip().startswith('Para papá'):
                nota = [l.strip() for l in resto.strip().split('\n') if l.strip()]
            elif cab.strip().startswith('Español'):
                titulo_es = cab.split('|', 1)[1].strip()
                p_es = parrafos(resto)
                es = dict(titulo=titulo_es, p=p_es, palabras=contar(p_es))
            else:
                raise AssertionError(f'bloque @@ desconocido en {f[0]}: {cab}')
        paras = parrafos(body)
        c = dict(id=f[0], semana=int(f[1]), dia=f[2], momento=f[3], tipo=f[4], titulo=f[5], tema=f[6],
                 fuente=f[7], palabras=contar(paras), p=paras, lang='en' if f[4] == 'en' else 'es',
                 imprimible=f[4] not in NO_IMPRIMIBLE)
        if nota:
            c['nota'] = nota
        if es:
            c['es'] = es
        out.append(c)
    return out


def parrafos(txt):
    return [p.strip() for p in txt.strip().split('\n\n') if p.strip()]


def contar(paras):
    return sum(len(re.findall(r"[\wÁÉÍÓÚáéíóúñÑüÜ.'’]+", p)) for p in paras)
