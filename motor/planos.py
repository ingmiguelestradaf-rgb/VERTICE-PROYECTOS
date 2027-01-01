"""Dibujo de plantas arquitectónicas, fachadas, cortes, conjunto y láminas."""
import math
from . import layout
from .dxf import DXF, ROJO, AMARILLO, VERDE, CIAN, AZUL, MAGENTA, BLANCO, GRIS, GRIS_CLARO, NARANJA

TI, TE = 0.075, 0.125          # medio muro interior / exterior


def capas_arq(dx):
    dx.capa("A-MUROS", BLANCO); dx.capa("A-VANOS", CIAN); dx.capa("A-PUERTAS", AMARILLO)
    dx.capa("A-TEXTO", VERDE); dx.capa("COTAS", GRIS); dx.capa("A-ESCALERA", MAGENTA)
    dx.capa("A-EXTERIOR", 82); dx.capa("A-LIMITE", ROJO, "DASHED"); dx.capa("A-FACHADA", BLANCO)
    dx.capa("A-FACHADA-VIDRIO", CIAN); dx.capa("A-CORTE", BLANCO); dx.capa("LAMINA", GRIS_CLARO)
    dx.capa("A-AREA", 252)


def _huecos(vanos, eje, c, a, b, tol=0.02):
    hs = []
    for v in vanos:
        if v["eje"] == eje and abs(v["c"] - c) < tol and v["b"] > a and v["a"] < b:
            hs.append((max(a, v["a"]), min(b, v["b"])))
    return sorted(hs)


def _linea_huecos(dx, eje, c_dib, a, b, hs, capa):
    cur = a
    for h0, h1 in hs + [(b, b)]:
        if h0 > cur + 1e-3:
            if eje == "h":
                dx.linea((cur, c_dib), (h0, c_dib), capa)
            else:
                dx.linea((c_dib, cur), (c_dib, h0), capa)
        cur = max(cur, h1)


def planta_arq(dx, blq, cuartos, vanos, ox=0.0, oy=0.0, texto=True, cotas=True, esp=(0.15, 0.15)):
    """Dibuja una planta. ox, oy: desplazamiento para acomodar varias plantas en la lámina."""
    T = lambda p: (p[0] + ox, p[1] + oy)
    vv = [dict(v, c=v["c"] + (oy if v["eje"] == "h" else ox),
               a=v["a"] + (ox if v["eje"] == "h" else oy), b=v["b"] + (ox if v["eje"] == "h" else oy)) for v in vanos]
    escala_txt = max(0.18, min(1.2, max(blq["w"], blq["d"]) / 90))
    for c in cuartos:
        if c["contenedor"] and c["t"] != "unidad":
            continue
        x, y, w, d = c["x"] + ox, c["y"] + oy, c["w"], c["d"]
        ih = esp[0] / 2 if not c["contenedor"] else TI * 0.4      # muros en X (bordes horizontales)
        iv = esp[1] / 2 if not c["contenedor"] else TI * 0.4      # muros en Y (bordes verticales)
        capa = "A-MUROS"
        _linea_huecos(dx, "h", y + ih, x + iv, x + w - iv, _huecos(vv, "h", y, x, x + w), capa)
        _linea_huecos(dx, "h", y + d - ih, x + iv, x + w - iv, _huecos(vv, "h", y + d, x, x + w), capa)
        _linea_huecos(dx, "v", x + iv, y + ih, y + d - ih, _huecos(vv, "v", x, y, y + d), capa)
        _linea_huecos(dx, "v", x + w - iv, y + ih, y + d - ih, _huecos(vv, "v", x + w, y, y + d), capa)
        if c["contenedor"]:
            continue
        if texto:
            h = max(0.12, min(escala_txt * 1.4, min(w, d) / 7))
            # el nombre no rebasa el ancho del local (en deptos de 3.6 m "RECÁMARA PRINCIPAL" se encimaba con el
            # nombre del local vecino); ancho medido en lámina ≈ 0.95·h por carácter en mayúsculas
            h0 = h
            lineas = [c["n"].upper()]
            h = max(0.08, min(h0, 0.92 * w / (0.95 * max(1, len(c["n"])))))
            pal = lineas[0].split()
            if len(pal) > 1 and h < h0 and d > h0 * 6:
                # nombre largo en local angosto (p. ej. "RECÁMARA PRINCIPAL" en recámaras de 3 m de los deptos
                # de 6 por nivel): en dos renglones en vez de encogerlo hasta quedar ilegible
                k = min(range(1, len(pal)), key=lambda i: max(len(" ".join(pal[:i])), len(" ".join(pal[i:]))))
                l2 = [" ".join(pal[:k]), " ".join(pal[k:])]
                h2 = max(0.08, min(h0, 0.92 * w / (0.95 * max(len(s) for s in l2))))
                if h2 > h * 1.15:
                    lineas, h = l2, h2
            nmax = max(len(s) for s in lineas)
            yt = y + d / 2
            for cx, cy, b_, h_ in blq.get("columnas", ()):
                # el rótulo baja si una columna exenta le cae encima
                if abs(cx + ox - x - w / 2) < 0.48 * h * nmax + b_ / 2 and abs(cy + oy - yt) < h * 1.6 * len(lineas) + h_ / 2 \
                        and x + 0.5 < cx + ox < x + w - 0.5 and y + 0.5 < cy + oy < y + d - 0.5:
                    yt = cy + oy - h_ / 2 - h * 1.4
            for i, s in enumerate(lineas):
                dx.texto((x + w / 2, yt + h * 0.3 + h * 1.25 * (len(lineas) - 1 - i)), s, h, "A-TEXTO", centrado=True)
            dx.texto((x + w / 2, yt - h * 1.0), f"{w * d:.1f} m2", h * 0.75, "A-AREA", centrado=True)
        if c["t"] == "escalera":
            _escalera(dx, c, ox, oy)
    # perímetro exterior
    bx, by, bw, bd = blq["x"] + ox, blq["y"] + oy, blq["w"], blq["d"]
    _linea_huecos(dx, "h", by - TE, bx - TE, bx + bw + TE, _huecos(vv, "h", by, bx, bx + bw), "A-MUROS")
    _linea_huecos(dx, "h", by + bd + TE, bx - TE, bx + bw + TE, _huecos(vv, "h", by + bd, bx, bx + bw), "A-MUROS")
    _linea_huecos(dx, "v", bx - TE, by - TE, by + bd + TE, _huecos(vv, "v", bx, by, by + bd), "A-MUROS")
    _linea_huecos(dx, "v", bx + bw + TE, by - TE, by + bd + TE, _huecos(vv, "v", bx + bw, by, by + bd), "A-MUROS")
    for v in vv:
        _vano(dx, v)
    # columnas de marcos (mismas que E-01 y E-02): antes las plantas de edificios no las mostraban y no se veía si una
    # columna caía en una puerta
    for cx, cy, b_, h_ in blq.get("columnas", ()):
        dx.rect(cx + ox - b_ / 2, cy + oy - h_ / 2, b_, h_, "A-MUROS")
    # muros de concreto del núcleo (mismos que E-01 y E-02)
    for eje_, c_, a_, b_, e_ in blq.get("muros_cortante", ()):
        if eje_ == "h":
            dx.rect(a_ + ox, c_ - e_ / 2 + oy, b_ - a_, e_, "A-MUROS")
        else:
            dx.rect(c_ - e_ / 2 + ox, a_ + oy, e_, b_ - a_, "A-MUROS")
    PG = blq.get("pergola")
    if PG and cuartos and cuartos[0].get("piso", 0) == 0:
        # pérgola posterior: proyección, viga madrina y postes (antes sólo aparecía en fachada y render)
        n_ = max(1, int((PG["x1"] - PG["x0"]) / 0.45))
        for i in range(n_):
            q0, q1 = (PG["x0"] + (PG["x1"] - PG["x0"]) * t_ / n_ for t_ in (i, i + 0.65))
            dx.linea((q0 + ox, PG["y1"] + oy), (q1 + ox, PG["y1"] + oy), "COTAS")
        for q in (PG["x0"], PG["x1"]):
            for i in range(5):
                q0, q1 = (PG["y0"] + (PG["y1"] - PG["y0"]) * t_ / 5 for t_ in (i, i + 0.65))
                dx.linea((q + ox, q0 + oy), (q + ox, q1 + oy), "COTAS")
        for xx in PG["postes"]:
            dx.rect(xx + ox, PG["y_poste"] + oy, PG["poste"], PG["poste"], "A-MUROS")
        if texto:
            dx.texto(((PG["x0"] + PG["x1"]) / 2 + ox, (PG["y0"] + PG["y_poste"]) / 2 + oy), f"PÉRGOLA DE {PG.get('material', 'madera').upper()} (PROYECCIÓN)",
                     max(0.12, escala_txt * 0.6), "A-AREA", centrado=True)
    P = blq.get("pilotis")
    extra_cota = 0.0
    PO = blq.get("porche")
    if PO and not P and cuartos and cuartos[0].get("piso", 0) == 0:
        # porche de edificios: proyección de la cubierta y postes (antes sólo aparecía en fachadas y render)
        f = PO["fondo"]
        extra_cota = f + (0.35 + max(0.12, escala_txt * 0.6) if texto else 0.1)
        n_ = max(1, int((PO["x1"] - PO["x0"]) / 0.45))
        for i in range(n_):
            q0, q1 = (PO["x0"] + (PO["x1"] - PO["x0"]) * t_ / n_ for t_ in (i, i + 0.65))
            dx.linea((q0 + ox, blq["y"] - f + oy), (q1 + ox, blq["y"] - f + oy), "COTAS")
        for q in (PO["x0"], PO["x1"]):
            for i in range(4):
                dx.linea((q + ox, blq["y"] - f * i / 4 + oy), (q + ox, blq["y"] - f * (i + 0.65) / 4 + oy), "COTAS")
        for xx in PO["postes"]:
            dx.rect(xx + ox, blq["y"] - f + oy, 0.2, 0.2, "A-MUROS")
        if texto:
            dx.texto(((PO["x0"] + PO["x1"]) / 2 + ox, blq["y"] - f - 0.35 + oy), "PORCHE DE MADERA (PROYECCIÓN)",
                     max(0.12, escala_txt * 0.6), "A-AREA", centrado=True)
    if P and cuartos and cuartos[0].get("piso", 0) == 0:
        # la cota inferior se recorre por fuera de la marquesina y de su leyenda (antes se encimaban)
        extra_cota = P["fondo"] + (0.35 + max(0.12, escala_txt * 0.6) if texto else 0.1)
        # marquesina sobre pilotis: proyección punteada y columnas circulares (antes no aparecía en planta)
        f, r_ = P["fondo"], P["diam"] / 2
        for (p0, p1) in (((P["x0"], blq["y"] - f), (P["x1"], blq["y"] - f)), ((P["x0"], blq["y"]), (P["x0"], blq["y"] - f)),
                         ((P["x1"], blq["y"]), (P["x1"], blq["y"] - f))):
            L_ = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
            n_ = max(1, int(L_ / 0.45))
            for i in range(n_):
                t0, t1 = i / n_, min(1.0, (i + 0.65) / n_)
                dx.linea((p0[0] + (p1[0] - p0[0]) * t0 + ox, p0[1] + (p1[1] - p0[1]) * t0 + oy),
                         (p0[0] + (p1[0] - p0[0]) * t1 + ox, p0[1] + (p1[1] - p0[1]) * t1 + oy), "COTAS")
        yc = blq["y"] - f + r_ + 0.05
        for cx in P["cols"]:
            dx.circulo((cx + ox, yc + oy), r_, "A-MUROS")
        if texto:
            dx.texto(((P["x0"] + P["x1"]) / 2 + ox, blq["y"] - f - 0.35 + oy), "MARQUESINA SOBRE PILOTIS (PROYECCIÓN)",
                     max(0.12, escala_txt * 0.6), "A-AREA", centrado=True)
    if cotas:
        # texto de cota proporcional al bloque (antes 0.20 m fijo: en naves de 48 x 81 m la cifra medía 2 px en AP-02)
        hc = max(0.2, max(bw, bd) / 90)
        dx.cota((bx - TE, by - TE), (bx + bw + TE, by - TE), -1.2 - escala_txt - extra_cota, h=hc)
        dx.cota((bx - TE, by - TE), (bx - TE, by + bd + TE), 1.2 + escala_txt, h=hc)


def _jambas(dx, v, t=0.13):
    for p in (v["a"], v["b"]):
        if v["eje"] == "h":
            dx.linea((p, v["c"] - t), (p, v["c"] + t), "A-MUROS")
        else:
            dx.linea((v["c"] - t, p), (v["c"] + t, p), "A-MUROS")


def _vano(dx, v):
    if v["tipo"] != "vano":
        _jambas(dx, v)
    a, b, c = v["a"], v["b"], v["c"]
    if v["tipo"] == "ventana":
        for off in (-0.03, 0.03):
            if v["eje"] == "h":
                dx.linea((a, c + off), (b, c + off), "A-VANOS")
            else:
                dx.linea((c + off, a), (c + off, b), "A-VANOS")
    elif v["tipo"] == "vano":
        pass
    elif v["tipo"] == "porton":
        if v["eje"] == "h":
            dx.linea((a, c), (b, c), "A-VANOS")
        else:
            dx.linea((c, a), (c, b), "A-VANOS")
        if v.get("acceso") and v["eje"] == "h" and v.get("lado") in ("S", "N"):
            # puerta de vidrio del local comercial en el tramo menor del aparador: una hoja o dos si pasa de 1.30 m
            an = min(b - a, 1.8)
            m, s = (a + b) / 2, 1 if v["lado"] == "S" else -1
            p0, p1 = m - an / 2, m + an / 2
            for h, e in ([(p0, p1)] if an <= 1.3 else [(p0, m), (p1, m)]):
                dx.linea((h, c), (h, c + s * abs(e - h)), "A-PUERTAS")
                _arc90(dx, (h, c), abs(e - h), 90 if s > 0 else 270, 0 if e > h else 180)
    elif v["tipo"] == "puerta_ext" and v.get("corrediza"):
        # cancel corredizo: dos hojas de vidrio traslapadas, sin abatimiento
        m = (a + b) / 2
        for (p0, p1, off) in ((a, m + 0.05, -0.04), (m - 0.05, b, 0.04)):
            if v["eje"] == "h":
                dx.linea((p0, c + off), (p1, c + off), "A-VANOS")
            else:
                dx.linea((c + off, p0), (c + off, p1), "A-VANOS")
    elif v.get("elevador"):
        # puerta corrediza de elevador: dos hojas sobre el paño
        for off in (-0.04, 0.04):
            if v["eje"] == "h":
                dx.linea((a, c + off), (b, c + off), "A-PUERTAS")
            else:
                dx.linea((c + off, a), (c + off, b), "A-PUERTAS")
    elif v["tipo"] in ("puerta", "puerta_ext"):
        hojas = [(a, b)] if v["tipo"] == "puerta" else [(a, (a + b) / 2), (b, (a + b) / 2)]
        for h, e in hojas:
            wd = abs(e - h)
            dirx = 1 if e > h else -1
            if v["eje"] == "h":
                s = 1 if v.get("cy", c + 1) - c + (0.0001) > 0 else -1
                if v["tipo"] == "puerta_ext":
                    s = 1
                dx.linea((h, c), (h, c + s * wd), "A-PUERTAS")
                _arc90(dx, (h, c), wd, 90 if s > 0 else 270, 0 if dirx > 0 else 180)
            else:
                s = 1 if v.get("cx", c + 1) - c > 0 else -1
                dx.linea((c, h), (c + s * wd, h), "A-PUERTAS")
                _arc90(dx, (c, h), wd, 0 if s > 0 else 180, 90 if dirx > 0 else 270)


def _arc90(dx, cen, r, g0, g1):
    a0, a1 = sorted((g0, g1))
    if a1 - a0 > 180:
        a0, a1 = a1, a0 + 360
    dx.arco(cen, r, a0, a1, "A-PUERTAS")


def _escalera(dx, c, ox, oy):
    x, y, w, d = c["x"] + ox, c["y"] + oy, c["w"], c["d"]
    if "Elevador" in c["n"]:
        n = max(1, int(w // 2.2)) if w >= d else max(1, int(d // 2.2))
        for k in range(n):
            if w >= d:
                cx0, cx1, cy0, cy1 = x + w * k / n + 0.2, x + w * (k + 1) / n - 0.2, y + 0.3, y + min(d, 2.4) - 0.2
            else:
                cx0, cx1, cy0, cy1 = x + 0.3, x + min(w, 2.4) - 0.2, y + d * k / n + 0.2, y + d * (k + 1) / n - 0.2
            dx.rect(cx0, cy0, cx1 - cx0, cy1 - cy0, "A-ESCALERA")
            dx.linea((cx0, cy0), (cx1, cy1), "A-ESCALERA"); dx.linea((cx0, cy1), (cx1, cy0), "A-ESCALERA")
        return
    # escalera en "U": dos tramos a lo largo del lado mayor, descanso al fondo
    larg = w >= d
    L, A = (w, d) if larg else (d, w)
    huella = 0.28
    desc = max(1.0, A / 2)
    run = L - desc - 0.1
    n = int(run / huella)
    ini = 0.05

    def P(a, b):
        """a: avance a lo largo del tramo, b: posición transversal."""
        return (x + a, y + b) if larg else (x + b, y + a)
    dx.linea(P(ini, A / 2), P(ini + run, A / 2), "A-ESCALERA")              # muro intermedio
    dx.linea(P(ini + run, 0.05), P(ini + run, A - 0.05), "A-ESCALERA")      # borde del descanso
    for k in range(1, n + 1):
        p = ini + k * huella
        if p >= ini + run:
            break
        dx.linea(P(p, 0.05), P(p, A / 2 - 0.05), "A-ESCALERA")
        dx.linea(P(p, A / 2 + 0.05), P(p, A - 0.05), "A-ESCALERA")
    # flecha de recorrido
    q1, q2 = A * 0.25, A * 0.75
    ruta = [P(ini + 0.3, q1), P(ini + run + desc / 2, q1), P(ini + run + desc / 2, q2), P(ini + 0.5, q2)]
    dx.polilinea(ruta, "A-ESCALERA")
    fin = ruta[-1]
    t = 0.18
    if larg:
        dx.polilinea([(fin[0] + t, fin[1] + t * 0.6), fin, (fin[0] + t, fin[1] - t * 0.6)], "A-ESCALERA")
    else:
        dx.polilinea([(fin[0] - t * 0.6, fin[1] + t), fin, (fin[0] + t * 0.6, fin[1] + t)], "A-ESCALERA")
    dx.circulo(ruta[0], 0.07, "A-ESCALERA")
    sube = c.get("piso", 0) == 0
    ultimo = c.get("ultimo", False)
    etq = "SUBE" if sube else ("BAJA" if ultimo else "SUBE / BAJA")
    pt = P(ini + 0.15, q1 + 0.15)
    dx.texto(pt, etq, 0.14, "A-ESCALERA")
    if not sube:   # línea de corte de la planta superior
        dx.linea(P(ini + run * 0.45, 0.05), P(ini + run * 0.6, A / 2 - 0.05), "A-ESCALERA")


def exteriores(dx, proy, ox=0.0, oy=0.0):
    t = proy["terreno"]
    F, Fo = t["frente"], t["fondo"]
    th = max(0.22, F / 75)
    dx.rect(ox, oy, F, Fo, "A-LIMITE")
    # banqueta 2.0 m y arroyo de calle
    dx.linea((ox - 3, oy - 2.0), (ox + F + 3, oy - 2.0), "A-EXTERIOR")
    dx.linea((ox - 3, oy - 2.15), (ox + F + 3, oy - 2.15), "A-EXTERIOR")
    dx.texto((ox + F * 0.02, oy - 1.2), "BANQUETA", th * 0.8, "A-TEXTO")
    dx.texto((ox + F / 2, oy - 4.5), "C A L L E", th * 1.3, "A-TEXTO", centrado=True)
    hc = max(0.2, max(F, Fo) / 120)     # cifras legibles en terrenos grandes (antes 0.20 m fijo: invisibles en AP-01)
    dx.cota((ox, oy - 6.5), (ox + F, oy - 6.5), -0.1, h=hc)
    dx.cota((ox + F, oy), (ox + F, oy + Fo), -(3.0 + th * 4), h=hc)
    # colindancias
    if F < 40:
        for xx, rot in ((ox - th * 1.6, 90), (ox + F + th * 2.4, 90)):
            dx.texto((xx, oy + Fo * 0.62), "COLINDANCIA", th * 0.8, "A-TEXTO", rot=rot)
    dx.texto((ox + F / 2, oy + Fo + th * 1.6), "COLINDANCIA", th * 0.8, "A-TEXTO", centrado=True)
    # restricciones del bloque principal
    bl = max(proy["bloques"], key=lambda b: b["w"] * b["d"])
    if bl["y"] > 0.3:
        dx.cota((ox + bl["x"] + bl["w"] * 0.85, oy), (ox + bl["x"] + bl["w"] * 0.85, oy + bl["y"]), 0.6, h=hc)
    post = Fo - (bl["y"] + bl["d"])
    if post > 0.3:
        dx.cota((ox + bl["x"] + bl["w"] * 0.85, oy + bl["y"] + bl["d"]), (ox + bl["x"] + bl["w"] * 0.85, oy + Fo), 0.6, h=hc)
    if bl["x"] > 0.5:
        dx.cota((ox, oy + bl["y"] + bl["d"] * 0.5), (ox + bl["x"], oy + bl["y"] + bl["d"] * 0.5), 0.6, h=hc)
    for e in proy["exteriores"]:
        x, y, w, d, r = e["x"] + ox, e["y"] + oy, e["w"], e["d"], e.get("r", 0)
        tp = e["tipo"]
        lx, ly, cen = x + 0.4, y + 0.4, False
        if tp in ("alberca", "espejo_agua"):
            dx.rect(x, y, w, d, "A-EXTERIOR"); dx.rect(x + 0.3, y + 0.3, w - 0.6, d - 0.6, "A-EXTERIOR")
            lx, ly, cen = x + w / 2, y + d / 2, True
        elif tp == "estacionamiento":
            dx.rect(x, y, w, d, "A-EXTERIOR")
            _cajones(dx, x, y, w, d)
            lx, ly = x + 0.6, y + d - th * 1.6
        elif tp == "rio":
            dx.circulo((x, y), r, "A-EXTERIOR"); dx.circulo((x, y), r - 6, "A-EXTERIOR")
            lx, ly, cen = x, y, True
        elif tp in ("rueda", "carrusel"):
            dx.circulo((x, y), r, "A-EXTERIOR"); dx.circulo((x, y), 1.0, "A-EXTERIOR")
            lx, ly, cen = x, y - r - th * 2, True
        elif tp == "montaña_rusa":
            pts = [(x + w / 2 + w / 2 * math.cos(a) * (1 + 0.25 * math.sin(3 * a)),
                    y + d / 2 + d / 2 * math.sin(a)) for a in [i * 2 * math.pi / 60 for i in range(60)]]
            dx.polilinea(pts, "A-EXTERIOR", True)
            lx, ly, cen = x + w / 2, y + d / 2, True
        elif tp == "palapas":
            for i in range(3):
                for j in range(3):
                    dx.circulo((x + w * (i + .5) / 3, y + d * (j + .5) / 3), 2.0, "A-EXTERIOR")
        elif tp == "cancha":
            dx.rect(x, y, w, d, "A-EXTERIOR"); dx.linea((x + w / 2, y), (x + w / 2, y + d), "A-EXTERIOR")
            dx.circulo((x + w / 2, y + d / 2), min(w, d) / 6, "A-EXTERIOR")
        elif tp == "acceso":
            dx.rect(x, y, w, d, "A-EXTERIOR")
            lx, ly = x + 0.4, y + d * 0.35
        elif tp == "area_verde" and any(o["tipo"] != "area_verde" and o["x"] >= e["x"] and o["y"] >= e["y"] for o in proy["exteriores"]):
            dx.rect(x, y, w, d, "A-EXTERIOR")
            lx, ly = x + 0.4, y + d - th * 1.6
        else:
            dx.rect(x, y, w, d, "A-EXTERIOR")
            lx, ly = x + 0.4, y + d - th * 1.6
        dx.texto((lx, ly), e.get("nombre", tp).upper(), th, "A-TEXTO", centrado=cen)


def cuadro_areas(dx, x, y, filas, h):
    """Tabla de áreas dibujada con texto y líneas."""
    ancho = h * 29
    dx.texto((x, y + h * 0.6), "CUADRO DE ÁREAS", h * 1.1, "A-TEXTO")
    yy = y - h * 0.4
    for i, (a, b) in enumerate(filas):
        dx.linea((x, yy), (x + ancho, yy), "COTAS")
        dx.texto((x + h * 0.3, yy - h * 1.25), a, h * 0.85, "A-TEXTO")
        dx.texto((x + ancho * 0.72, yy - h * 1.25), b, h * 0.85, "A-TEXTO")
        yy -= h * 1.9
    dx.linea((x, yy), (x + ancho, yy), "COTAS")
    dx.linea((x, y - h * 0.4), (x, yy), "COTAS"); dx.linea((x + ancho, y - h * 0.4), (x + ancho, yy), "COTAS")
    dx.linea((x + ancho * 0.7, y - h * 0.4), (x + ancho * 0.7, yy), "COTAS")


def _cajones(dx, x, y, w, d):
    """Cajones de 2.50 x 5.00 m en baterías a 90° con pasillo de 6.0 m."""
    cajon, fondo, pas = 2.5, 5.0, 6.0
    fila, yy = 0, y + 0.5
    while yy + fondo <= y + d - 0.5:
        n = int((w - 1.0) // cajon)
        for k in range(n + 1):
            xx = x + 0.5 + k * cajon
            dx.linea((xx, yy), (xx, yy + fondo), "A-EXTERIOR")
        dx.linea((x + 0.5, yy + (fondo if fila % 2 == 0 else 0)), (x + 0.5 + n * cajon, yy + (fondo if fila % 2 == 0 else 0)), "A-EXTERIOR")
        yy += fondo + (pas if fila % 2 == 0 else 0)
        fila += 1


def contar_cajones(w, d):
    n = int((w - 1.0) // 2.5)
    filas, yy, f = 0, 0.5, 0
    while yy + 5.0 <= d - 0.5:
        filas += 1
        yy += 5.0 + (6.0 if f % 2 == 0 else 0)
        f += 1
    return n * filas


def cuadro(dx, x0, y0, x1, y1, datos):
    """Marco de lámina, cuadro de datos y norte."""
    m = max(1.0, (x1 - x0) / 60)
    ancho = x1 - x0 + 2 * m
    W = max(2.2, ancho * 0.42)
    h = W / 44
    H = h * 11.5
    X0, X1 = x0 - m, x1 + m
    if ancho < W * 1.95:
        X1 = X0 + W * 1.95
    bx, by = X1 - W, y0 - m - H
    dx.rect(X0, y0 - m, X1 - X0, y1 - y0 + 2 * m, "LAMINA")
    dx.rect(X0, by, X1 - X0, H, "LAMINA")
    dx.linea((bx, by), (bx, by + H), "LAMINA")
    lineas = [("VÉRTICE  Ingeniería, Arquitectura y Proyectos", 1.3), (datos["proyecto"], 1.05), (datos["plano"], 1.05),
              (f"Clave: {datos['clave']}   Fecha: {datos['fecha']}   Unidades: metros", 0.72),
              (datos.get("leyenda", "Anteproyecto generado automáticamente — sin validez para construcción"), 0.72),
              ("Para revisión de: Ing. Miguel Estrada (DRO / Perito en edificación)", 0.72)]
    yy = by + H - h * 1.7
    for t, f in lineas:
        dx.texto((bx + h * 0.8, yy), t, h * f, "LAMINA")
        yy -= h * f * 1.75
    # norte y notas a la izquierda del cuadro
    r = H * 0.28
    nx, ny = X0 + r * 1.6, by + H / 2
    dx.circulo((nx, ny), r, "LAMINA")
    dx.polilinea([(nx, ny + r), (nx - r * 0.35, ny - r * 0.55), (nx, ny - r * 0.2), (nx + r * 0.35, ny - r * 0.55)], "LAMINA", True)
    dx.texto((nx, ny + r * 1.3), "N", r * 0.5, "LAMINA", centrado=True)
    disp = bx - (nx + r * 2)
    hn = min(h * 0.62, disp / 50) if disp > 0 else 0
    if hn > 0.02:
        yy = by + H - h * 1.7
        for t in datos.get("notas", [])[:6]:
            dx.texto((nx + r * 2, yy), t, hn, "LAMINA")
            yy -= hn * 1.9


# ------------------------------------------------------------ fachadas y corte
def altura_cubierta(blq, corr):
    cub = corr["cubierta"]
    span = min(blq["w"], blq["d"])
    pend = {"dos_aguas": 0.30, "cuatro_aguas": 0.30, "dos_aguas_pronunciada": 0.80, "una_agua": 0.12,
            "una_agua_baja": 0.08, "cuatro_aguas_baja": 0.18, "dos_aguas_baja": 0.18, "curva": 0.20,
            "inclinada_irregular": 0.15}.get(cub, 0)
    if blq["sistema"] == "acero" and pend == 0:
        pend = 0.05
    if blq["sistema"] == "acero":
        pend = min(pend, 0.10)
    r = pend * span / (1 if cub.startswith("una") or cub == "inclinada_irregular" else 2)
    return min(r, 8.0 if blq["sistema"] != "mamposteria" else 3.2)


def alturas(blq):
    zs, z = [], blq.get("z0", 0.0)
    for n in blq["niveles"]:
        for _ in range(n["rep"]):
            zs.append((z, n["h"], n))
            z += n["h"]
    return zs, z


def fachada(dx, proy, lays, corr, ox, oy, lado="S"):
    """Alzado ortogonal. lado S: eje horizontal = x. lado E: eje horizontal = y."""
    t = proy["terreno"]
    Lt = t["frente"] if lado == "S" else t["fondo"]
    dx.linea((ox - 2, oy), (ox + Lt + 2, oy), "A-FACHADA")
    orden = sorted(proy["bloques"], key=lambda b: -(b["y"] if lado == "S" else b["x"] + b["w"]))
    for blq in orden:
        a0 = blq["x"] if lado == "S" else blq["y"]
        L = blq["w"] if lado == "S" else blq["d"]
        zs, ztop = alturas(blq)
        z0 = blq.get("z0", 0.0)
        x0 = ox + a0
        dx.rect(x0, oy + z0, L, ztop - z0, "A-FACHADA")
        par = layout.altura_pretil(corr["cubierta"])
        if par:
            dx.rect(x0, oy + ztop, L, par, "A-FACHADA")
        r = altura_cubierta(blq, corr)
        cub = corr["cubierta"]
        if r > 0:
            ridge_x = blq["w"] >= blq["d"]
            frontal_gable = (lado == "S" and not ridge_x) or (lado == "E" and ridge_x)
            al = layout.alero(blq, 0.6 if "alero" in " ".join(corr["rasgos"]) or cub.startswith("cuatro") else 0.3)
            if cub == "curva":
                # perfil de la bóveda sólo en las fachadas que miran los arcos; en las otras se ve la generatriz de la
                # clave (antes se dibujaba un arco en las cuatro fachadas, imposible en una bóveda de cañón)
                if (lado == "S") == layout.boveda_arcos_en_x(blq):
                    pts = [(x0 - al + (L + 2 * al) * i / 20, oy + ztop + r * 4 * (i / 20) * (1 - i / 20)) for i in range(21)]
                    dx.polilinea(pts, "A-FACHADA")
                else:
                    dx.polilinea([(x0 - al, oy + ztop), (x0 - al, oy + ztop + r), (x0 + L + al, oy + ztop + r),
                                  (x0 + L + al, oy + ztop)], "A-FACHADA")
            elif cub.startswith("una"):
                # Cubierta a una agua: baja al frente (sur, y0) y sube hacia el fondo (norte), como en los renders.
                if lado == "S":
                    dx.polilinea([(x0 - al, oy + ztop), (x0 + L + al, oy + ztop), (x0 + L + al, oy + ztop + r),
                                  (x0 - al, oy + ztop + r)], "A-FACHADA", True)
                    dx.linea((x0 - al, oy + ztop + 0.1), (x0 + L + al, oy + ztop + 0.1), "A-FACHADA")
                else:
                    dx.polilinea([(x0 - al, oy + ztop), (x0 + L + al, oy + ztop), (x0 + L + al, oy + ztop + r),
                                  (x0 - al, oy + ztop + 0.1)], "A-FACHADA", True)
            elif cub == "inclinada_irregular":
                # plano único con doble pendiente (layout.irregular_z): en la fachada sur se ve el borde norte (alto) como
                # silueta y el alero sur (bajo) inclinado al frente; en la oriente, el borde oriente de sur a norte
                zi = lambda u, v: oy + ztop + layout.irregular_z(r, u, v)
                if lado == "S":
                    dx.polilinea([(x0 - al, oy + ztop), (x0 + L + al, oy + ztop), (x0 + L + al, zi(1, 1)), (x0 - al, zi(0, 1))],
                                 "A-FACHADA", True)
                    dx.linea((x0 - al, zi(0, 0)), (x0 + L + al, zi(1, 0)), "A-FACHADA")
                else:
                    dx.polilinea([(x0 - al, oy + ztop), (x0 + L + al, oy + ztop), (x0 + L + al, zi(1, 1)), (x0 - al, zi(1, 0))],
                                 "A-FACHADA", True)
            elif frontal_gable:
                dx.polilinea([(x0 - al, oy + ztop), (x0 + L / 2, oy + ztop + r), (x0 + L + al, oy + ztop)], "A-FACHADA", True)
            elif cub.startswith("cuatro"):
                # limatesas a 45° desde las esquinas, igual que render, Blender y A-04 (antes r x 1.5: cumbrera de 15 m en vez de 2 m)
                k_ = min(blq["w"], blq["d"]) / 2
                dx.polilinea([(x0 - al, oy + ztop), (x0 + k_, oy + ztop + r),
                              (x0 + L - k_, oy + ztop + r), (x0 + L + al, oy + ztop)], "A-FACHADA", True)
            else:
                # dos aguas visto desde el alero: faldón entre el alero (ztop) y la cumbrera horizontal (ztop + r),
                # con los volados de los hastiales a ambos lados (antes se dibujaba como una sola agua)
                dx.polilinea([(x0 - al, oy + ztop), (x0 - al, oy + ztop + r), (x0 + L + al, oy + ztop + r),
                              (x0 + L + al, oy + ztop)], "A-FACHADA", True)
        # vanos del lado de la fachada
        bi = proy["bloques"].index(blq)
        nivel_vanos = {id(n): lays[bi][k][1] for k, n in enumerate(blq["niveles"])}
        for zb, h, n in zs:
            dx.linea((x0, oy + zb), (x0 + L, oy + zb), "A-FACHADA")
            for v in nivel_vanos[id(n)]:
                if v.get("lado") != lado:
                    continue
                a = (v["a"] if lado == "S" else v["a"]) + ox
                b = v["b"] + ox
                if v["tipo"] == "ventana":
                    z1, z2 = (1.6, 2.2) if v.get("alta") else (0.9 if h < 4 else 1.0, min(h - 0.3, 2.4 if h < 4 else h - 0.8))
                    if layout.es_cortina(corr, blq["niveles"].index(n), v):
                        z1, z2 = layout.ANTEPECHO_CORTINA, min(h - 0.35, 2.35)
                else:
                    z1, z2 = 0.0, layout.alto_puerta(v, h)
                capa = "A-FACHADA-VIDRIO" if v["tipo"] == "ventana" or v.get("vidrio") else "A-FACHADA"
                dx.rect(a, oy + zb + z1, b - a, z2 - z1, capa)
                if v["tipo"] == "porton" and not v.get("vidrio"):
                    for k in range(1, 6):
                        zz = zb + z1 + (z2 - z1) * k / 6
                        dx.linea((a, oy + zz), (b, oy + zz), "A-FACHADA")
        if lado == "E" and "pergola" in corr["rasgos"]:
            # pérgola posterior vista de canto (misma geometría que render y A-05 vía layout.pergola)
            PG = layout.pergola(blq)
            dx.rect(ox + PG["y0"], oy + z0 + PG["z"], PG["y1"] - PG["y0"], PG["viga"], "A-FACHADA")
            dx.rect(ox + PG["y_poste"], oy + z0, PG["poste"], PG["z"], "A-FACHADA")
        if lado == "E" and "pilotis" in corr["rasgos"] and len(zs) > 1:
            # marquesina y columnata vistas de canto en la lateral (como A-05; antes sólo aparecían en la sur y el corte)
            P = layout.pilotis(blq, nivel_vanos[id(zs[0][2])])
            zb1 = zs[1][0]
            dx.rect(ox + blq["y"] - P["fondo"], oy + zb1 - P["losa"], P["fondo"], P["losa"], "A-FACHADA")
            dx.rect(ox + blq["y"] - P["fondo"] + 0.05, oy + z0, P["diam"], zb1 - P["losa"] - z0, "A-FACHADA")
        if lado == "E" and "porche" in corr["rasgos"] and zs:
            # porche de la fachada principal visto de canto en la lateral (fondo 1.80 m, como render y A-05; antes
            # sólo aparecía en la fachada sur)
            PO = layout.porche(blq, nivel_vanos[id(zs[0][2])])
            if PO is not None:
                zv = PO["z"] - 0.18
                dx.rect(ox + blq["y"] - PO["fondo"], oy + z0 + zv, PO["fondo"], 0.32, "A-FACHADA")
                dx.rect(ox + blq["y"] - PO["fondo"], oy + z0, 0.2, zv, "A-FACHADA")
        if "volado" in corr["rasgos"] and blq["sistema"] != "acero":
            # losa en volado de la fachada principal: misma geometría que render, A-05 y Blender (layout.volado);
            # antes AP-03 no la dibujaba. En la lateral oriente se ve de canto, volando hacia la calle
            # (como en A-05).
            VO = layout.volado(blq, corr["rasgos"], lays[bi][1][1] if len(lays[bi]) > 1 else None)
            if lado == "S":
                dx.rect(ox + VO["x0"], oy + ztop - VO["peralte"], VO["x1"] - VO["x0"], VO["peralte"], "A-FACHADA")
            else:
                dx.rect(ox + blq["y"] - VO["fondo"], oy + ztop - VO["peralte"], VO["fondo"], VO["peralte"], "A-FACHADA")
        if "estructura_aparente" in corr["rasgos"] and blq["sistema"] != "mamposteria":
            # columnas aparentes de la retícula, de piso a azotea (antes AP-03 no las dibujaba)
            CA = layout.columnas_aparentes(blq)
            for q in CA[lado]:
                dx.rect(ox + q - CA["b"] / 2, oy + z0, CA["b"], ztop - z0, "A-FACHADA")
        if lado == "S" and "muro_acento" in corr["rasgos"]:
            # muro de acento en el paño ciego más ancho de la fachada principal, en toda la altura: mismo paño que el
            # render (hueco_mayor) y A-05; antes AP-03 no lo dibujaba
            ocup = sorted((v["a"] - 0.3, v["b"] + 0.3) for _, _, n in zs for v in nivel_vanos[id(n)] if v.get("lado") == "S")
            hs, cur = [], blq["x"]
            for a_, b_ in ocup:
                if a_ > cur:
                    hs.append((cur, a_))
                cur = max(cur, b_)
            hs.append((cur, blq["x"] + L))
            ma, mb = max(hs, key=lambda h_: h_[1] - h_[0])
            if mb - ma >= 0.9:
                for i in range(int((ztop - z0) / 0.3)):
                    zz = oy + z0 + i * 0.3
                    dx.linea((ox + ma, zz), (ox + mb, zz), "A-FACHADA")
                    xx = ox + ma + (0.4 if i % 2 else 0.0)
                    while xx < ox + mb - 0.05:
                        dx.linea((xx, zz), (xx, zz + 0.3), "A-FACHADA")
                        xx += 0.8
        if lado == "S" and len(zs) > 1:
            # parteluces y marco con la geometría del render
            zb1 = zs[1][0] - z0
            if "celosia" in corr["rasgos"] or "parteluces" in corr["rasgos"]:
                PL = layout.parteluces(blq, "celosia" in corr["rasgos"], lays[bi][1][1] if len(lays[bi]) > 1 else None)
                for xx in PL["xs"]:
                    dx.rect(x0 + xx - blq["x"], oy + z0 + zb1, PL["ancho"], ztop - z0 - zb1, "A-FACHADA")
            # porche y jardinera: misma geometría que A-05 y render (antes AP-03 no los dibujaba)
            v0 = nivel_vanos[id(zs[0][2])]
            PO = layout.porche(blq, v0)
            if "porche" in corr["rasgos"] and PO is not None:
                zv = PO["z"] - 0.18
                dx.rect(x0 + PO["x0"] - blq["x"], oy + z0 + zv, PO["x1"] - PO["x0"], 0.32, "A-FACHADA")
                for xx in PO["postes"]:
                    dx.rect(x0 + xx - blq["x"], oy + z0, 0.2, zv, "A-FACHADA")
            if "jardinera" in corr["rasgos"]:
                libres, cur = [], 0.0
                for a_, b_ in sorted((v["a"] - blq["x"], v["b"] - blq["x"]) for v in v0 if v.get("lado") == "S"):
                    if a_ - 0.3 > cur:
                        libres.append((cur, a_ - 0.3))
                    cur = max(cur, b_ + 0.3)
                libres.append((cur, L))
                ja, jb = max(libres, key=lambda q: q[1] - q[0])
                if jb - ja > 1.0:
                    dx.rect(x0 + ja + 0.1, oy + z0, jb - ja - 0.2, 0.5, "A-FACHADA")
            if "pilotis" in corr["rasgos"]:
                # marquesina de concreto sobre pilotis: misma geometría que render, A-05 y Blender
                P = layout.pilotis(blq, v0)
                e_, r_ = P["losa"], P["diam"] / 2
                dx.rect(ox + P["x0"], oy + z0 + zb1 - e_, P["x1"] - P["x0"], e_, "A-FACHADA")
                for cx in P["cols"]:
                    dx.rect(ox + cx - r_, oy + z0, 2 * r_, zb1 - e_, "A-FACHADA")
            if "ventana_corrida" in corr["rasgos"]:
                for zb, h, n in zs[1:]:
                    bc = layout.banda_corrida(nivel_vanos[id(n)])
                    if bc:
                        dx.rect(ox + bc[0] - 0.05, oy + zb + 0.85, bc[1] - bc[0] + 0.1, min(h - 0.3, 2.4) - 0.8, "A-FACHADA")
            if "marco" in corr["rasgos"]:
                fa, fb = layout.inicio_marco(nivel_vanos[id(zs[1][2])], blq["x"], L), L + 0.05
                dx.rect(x0 + fa, oy + z0 + zb1 - 0.3, fb - fa, ztop - z0 - zb1 + 0.3, "A-FACHADA")
                dx.rect(x0 + fa + 0.3, oy + z0 + zb1, fb - fa - 0.6, ztop - z0 - zb1 - 0.3, "A-FACHADA")
        # nivel de losa de azotea (NLA, como en A-05) fuera del paño y por debajo del arranque de la cubierta: antes
        # decía "NPT" y se encimaba con la bóveda, el alero o el pretil sobre la esquina poniente de la fachada
        dx.texto((x0 + L + 1.0, oy + ztop - 0.25), f"NLA +{ztop:.2f}", max(0.2, L / 80), "COTAS")
    dx.texto((ox + Lt / 2, oy - max(1.5, Lt / 25)), f"FACHADA {'PRINCIPAL (SUR)' if lado == 'S' else 'LATERAL (ORIENTE)'}",
             max(0.35, Lt / 50), "A-TEXTO", centrado=True)


def corte(dx, proy, lays, corr, ox, oy):
    """Corte longitudinal por el eje medio del bloque principal (plano y-z)."""
    blq = max(proy["bloques"], key=lambda b: b["w"] * b["d"] * len(b["niveles"]))
    bi = proy["bloques"].index(blq)
    xm = blq["x"] + blq["w"] * 0.37
    zs, ztop = alturas(blq)
    y0, L = blq["y"], blq["d"]
    dx.linea((ox + y0 - 3, oy), (ox + y0 + L + 3, oy), "A-CORTE")
    losa = 0.12 if blq["sistema"] == "mamposteria" else 0.25
    for k, (zb, h, n) in enumerate(zs + [(ztop, 0, None)]):
        dx.rect(ox + y0 - TE, oy + zb - losa if zb > blq.get("z0", 0) else oy + zb - 0.1, L + 2 * TE, losa, "A-CORTE")
        dx.texto((ox + y0 + L + 1.0, oy + zb), f"N +{zb:.2f}", max(0.18, L / 90), "COTAS")
    # muros cortados en cada nivel distinto
    for k, n in enumerate(blq["niveles"]):
        cuartos = lays[bi][k][0]
        cortes = sorted({round(c["y"], 2) for c in cuartos if c["x"] <= xm <= c["x"] + c["w"] and not c["contenedor"]}
                        | {round(y0 + L, 2)})
        for zb, h, nn in zs:
            if nn is not n:
                continue
            for yy in cortes:
                dx.rect(ox + yy - 0.075, oy + zb, 0.15, h - losa, "A-CORTE")
            for c in cuartos:
                if c["x"] <= xm <= c["x"] + c["w"] and not c["contenedor"] and h > 2.2:
                    nom = c["n"].upper()
                    # tamaño limitado por el ancho del local en el corte para que los nombres no se encimen
                    tam = min(0.5, (c["d"] - 0.3) / (0.9 * max(len(nom), 1)))
                    dx.texto((ox + c["y"] + c["d"] / 2, oy + zb + h * 0.45), nom,
                             max(0.12, tam), "A-TEXTO", centrado=True)
    P = blq.get("pilotis")
    if P and len(zs) > 1:
        zb1, f, e_ = zs[1][0], P["fondo"], P["losa"]
        dx.rect(ox + y0 - TE - f, oy + zb1 - e_, f, e_, "A-CORTE")                      # marquesina en voladizo
        r_ = P["diam"] / 2
        dx.rect(ox + y0 - f + 0.05, oy + blq.get("z0", 0.0), 2 * r_, zb1 - e_, "A-FACHADA")   # pilotis (vista)
    if corr["cubierta"] in ("plana", "plana_pretil"):
        par = layout.altura_pretil(corr["cubierta"])
        for yy in (y0 - TE, y0 + L + TE - 0.15):
            dx.rect(ox + yy, oy + ztop, 0.15, par, "A-CORTE")                     # pretil (antes faltaba en el corte)
    r = altura_cubierta(blq, corr)
    if r:
        cub = corr["cubierta"]
        al = layout.alero(blq, 0.4)
        if cub == "inclinada_irregular":
            # plano único con doble pendiente cortado en xm (layout.irregular_z)
            u = (xm - blq["x"] + al) / (blq["w"] + 2 * al)
            dx.polilinea([(ox + y0 - al, oy + ztop), (ox + y0 + L + al, oy + ztop),
                          (ox + y0 + L + al, oy + ztop + layout.irregular_z(r, u, 1)),
                          (ox + y0 - al, oy + ztop + layout.irregular_z(r, u, 0))], "A-CORTE", True)
        elif cub.startswith("una"):
            # una agua: sube del frente (y0) al fondo, igual que fachadas y renders
            dx.polilinea([(ox + y0 - al, oy + ztop), (ox + y0 + L + al, oy + ztop), (ox + y0 + L + al, oy + ztop + r),
                          (ox + y0 - al, oy + ztop + 0.1)], "A-CORTE", True)
        elif cub == "curva":
            # bóveda: el corte (plano y-z en xm) ve el arco sólo si los arcos van en y; si van en x corta la bóveda en
            # una generatriz horizontal a la altura que le toca a xm (antes siempre dibujaba un arco)
            if layout.boveda_arcos_en_x(blq):
                zc = layout.boveda_z(blq, al, r, x=xm)
                dx.polilinea([(ox + y0 - al, oy + ztop), (ox + y0 - al, oy + ztop + zc), (ox + y0 + L + al, oy + ztop + zc),
                              (ox + y0 + L + al, oy + ztop)], "A-CORTE")
            else:
                dx.polilinea([(ox + y0 - al + (L + 2 * al) * i / 20, oy + ztop + r * 4 * (i / 20) * (1 - i / 20)) for i in range(21)], "A-CORTE")
        elif blq["w"] >= blq["d"]:
            # cumbrera paralela a x: el corte (plano y-z) corta el hastial → triángulo
            dx.polilinea([(ox + y0 - al, oy + ztop), (ox + y0 + L / 2, oy + ztop + r), (ox + y0 + L + al, oy + ztop)], "A-CORTE")
        else:
            # cumbrera paralela al corte: faldón cortado a la altura que corresponde a xm y cumbrera vista detrás
            # (antes se dibujaba un hastial triangular que no coincidía con fachadas, azotea ni renders)
            zc = r * (min(xm - blq["x"], blq["x"] + blq["w"] - xm) + al) / (blq["w"] / 2 + al)
            k = min(blq["w"], blq["d"]) / 2 if cub.startswith("cuatro") else -al
            dx.polilinea([(ox + y0 - al, oy + ztop), (ox + y0 + k, oy + ztop + r), (ox + y0 + L - k, oy + ztop + r),
                          (ox + y0 + L + al, oy + ztop)], "A-CORTE")
            # faldón cortado: en cuatro aguas sólo existe entre las limatesas de los extremos (antes la losa cortada se
            # dibujaba en todo el largo y salía por fuera de la cubierta, encima del alero)
            ya = y0 - al + (k + al) * zc / r if cub.startswith("cuatro") else y0 - al
            dx.rect(ox + ya, oy + ztop + zc - 0.05, (y0 + L / 2 - ya) * 2, 0.1, "A-CORTE")
    dx.cota((ox + y0 - 1.5, oy), (ox + y0 - 1.5, oy + ztop), 1.0, h=max(0.2, L / 90))
    dx.texto((ox + y0 + L / 2, oy - max(1.5, L / 25)), "CORTE LONGITUDINAL A-A'", max(0.35, L / 50), "A-TEXTO", centrado=True)
