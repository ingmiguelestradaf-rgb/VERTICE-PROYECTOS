"""Distribución de espacios y vanos (puertas, ventanas, portones) por nivel."""
import math


EPS = 1e-3


def _lay(rect, zonas, eje, inv, out, padre, unidad):
    x, y, w, d = rect
    zonas = list(reversed(zonas)) if inv else list(zonas)
    tz = sum(z["p"] for z in zonas) or 1
    off = 0.0
    for z in zonas:
        cuartos = z["cuartos"]
        tc = sum(c["p"] for c in cuartos) or 1
        if eje == "y":
            zh = d * z["p"] / tz
            zr = (x, y + off, w, zh)
            off += zh
        else:
            zw = w * z["p"] / tz
            zr = (x + off, y, zw, d)
            off += zw
        o2 = 0.0
        for c in cuartos:
            if eje == "y":
                cw = zr[2] * c["p"] / tc
                r = (zr[0] + o2, zr[1], cw, zr[3])
                o2 += cw
            else:
                ch = zr[3] * c["p"] / tc
                r = (zr[0], zr[1] + o2, zr[2], ch)
                o2 += ch
            r = tuple(round(v, 3) for v in r)
            if c.get("sub"):
                # `eje` fija la dirección de las zonas internas (antes dependía sólo de la proporción del rectángulo:
                # un depto de 12 x 10.4 m y otro de 10 x 10.4 m quedaban girados 90° entre sí)
                sub_eje = c.get("eje") or ("y" if r[3] >= r[2] else "x")
                u = unidad
                if not c.get("grupo"):
                    u = len(out)
                    out.append(dict(n=c["n"], t=c["t"], x=r[0], y=r[1], w=r[2], d=r[3],
                                    contenedor=True, unidad=unidad))
                n0 = len(out)
                _lay(r, c["sub"], sub_eje, c.get("inv", False), out, c["n"] or padre, u)
                if c.get("rot"):
                    # unidad girada 180° (deptos de la crujía opuesta): fachada y acceso quedan del lado contrario.
                    # Con `inv` sólo se invertía el orden de las zonas y la fila norte quedaba con la sala hacia el
                    # pasillo (sin ventana) y las recámaras a la fachada
                    for o in out[n0:]:
                        o["x"] = round(2 * r[0] + r[2] - o["x"] - o["w"], 3)
                        o["y"] = round(2 * r[1] + r[3] - o["y"] - o["d"], 3)
            else:
                out.append(dict(n=c["n"], t=c["t"], x=r[0], y=r[1], w=r[2], d=r[3],
                                contenedor=False, unidad=unidad))


def _overlap(a0, a1, b0, b1):
    return max(a0, b0), min(a1, b1)


def vecinos(a, b):
    """Segmento compartido entre dos rectángulos: (eje, coord, ini, fin) o None."""
    # pared horizontal (y constante)
    for ya, yb in ((a["y"] + a["d"], b["y"]), (a["y"], b["y"] + b["d"])):
        if abs(ya - yb) < EPS:
            i, f = _overlap(a["x"], a["x"] + a["w"], b["x"], b["x"] + b["w"])
            if f - i > 0.85:
                return ("h", ya, i, f)
    for xa, xb in ((a["x"] + a["w"], b["x"]), (a["x"], b["x"] + b["w"])):
        if abs(xa - xb) < EPS:
            i, f = _overlap(a["y"], a["y"] + a["d"], b["y"], b["y"] + b["d"])
            if f - i > 0.85:
                return ("v", xa, i, f)
    return None


def bordes_ext(r, blq):
    """Bordes del cuarto que coinciden con el perímetro del bloque."""
    bx, by, bw, bd = blq["x"], blq["y"], blq["w"], blq["d"]
    out = []
    if abs(r["y"] - by) < EPS:
        out.append(("S", "h", by, r["x"], r["x"] + r["w"]))
    if abs(r["y"] + r["d"] - (by + bd)) < EPS:
        out.append(("N", "h", by + bd, r["x"], r["x"] + r["w"]))
    if abs(r["x"] - bx) < EPS:
        out.append(("O", "v", bx, r["y"], r["y"] + r["d"]))
    if abs(r["x"] + r["w"] - (bx + bw)) < EPS:
        out.append(("E", "v", bx + bw, r["y"], r["y"] + r["d"]))
    return out


PRIORIDAD = {
    "humedo": ["circ", "privado", "social", "servicio", "cocina"],
    "privado": ["circ", "escalera", "social", "privado"],
    "almacen": ["cocina", "circ", "servicio", "privado", "grande", "social"],
    "default": ["circ", "social", "grande", "cocina", "servicio", "privado"],
}
VENTANA_T = {"social", "privado", "cocina", "grande", "humedo"}
ANCHO_PUERTA = {"humedo": 0.8, "almacen": 0.8, "privado": 0.9, "escalera": 1.2, "grande": 2.0,
                "tecnico": 1.0, "servicio": 0.9, "social": 0.9, "cocina": 0.9}


def inicio_marco(vanos, bx, L, e=0.3, rel=0.38):
    """Arranque (local, desde el paño poniente de la fachada sur) del marco volumétrico de planta alta.
    Busca el macizo entre ventanas más cercano a rel·L donde quepa el poste (e) para que el marco
    no cruce una ventana; si no hay, regresa rel·L."""
    vs = sorted((v["a"] - bx, v["b"] - bx) for v in vanos if v.get("lado") == "S")
    huecos, cur = [], 0.0
    for a, b in vs:
        if a > cur:
            huecos.append((cur, a))
        cur = max(cur, b)
    huecos.append((cur, L))
    obj, mejor = rel * L, None
    for a, b in huecos:
        if b - a < e + 0.1 or a > 0.6 * L:
            continue
        f = min(max(obj, a + 0.05), b - e - 0.05)
        if mejor is None or abs(f - obj) < abs(mejor - obj):
            mejor = f
    return round(mejor, 3) if mejor is not None else obj


def cabezales(blq):
    """Coordenadas x (absolutas) de las columnas de los muros testeros (sur y norte) de una nave de acero: marcos en los
    extremos (y al centro si el claro pasa de 48 m) más columnas de fachada a cada ~8 m. La usan estructura.py (E-01/E-02)
    y la distribución de portones y puertas, para que ningún vano quede con una columna enmedio."""
    if blq.get("sistema") != "acero":
        return []
    w = blq["w"]
    ex = [0.0, w] if w <= 48 else [0.0, w / 2, w]
    n = max(1, round(w / 8))
    xs = ex + [w * k / n for k in range(1, n) if all(abs(w * k / n - e) > 1 for e in ex)]
    return sorted(round(blq["x"] + x, 3) for x in xs)


def alto_puerta(v, h):
    """Altura del dintel (m sobre el piso) de una puerta, portón o vano. En naves las puertas de emergencia y de personal
    miden 2.40 m y las cortinas de andén 3.50 m; antes tomaban h - 0.90 (10.10 m en una nave de 11 m) en AP-03 y render."""
    if v.get("anden"):
        return min(h - 0.3, 3.5)
    if v.get("emergencia") or v.get("personal"):
        return min(h - 0.3, 2.4)
    return min(h - 0.3, 2.4 if h < 3.2 else h - 0.9)


def librar_cabezales(blq, vanos, holgura=0.5):
    """Recorre (dentro del mismo muro) los vanos de los testeros de una nave que caen sobre una columna de fachada. Antes
    la puerta de los vestidores y tres cortinas de andén quedaban con una columna de 40 cm enmedio (E-02 vs AP-02)."""
    cols = cabezales(blq)
    if not cols:
        return vanos
    testeros = (blq["y"], blq["y"] + blq["d"])
    fuera = []
    for v in vanos:
        if v["eje"] != "h" or not any(abs(v["c"] - t) < EPS for t in testeros):
            fuera.append(v); continue
        a, b = v["a"], v["b"]
        choca = [c for c in cols if a - holgura < c < b + holgura]
        if not choca:
            fuera.append(v); continue
        L = b - a
        # claro entre columnas que contiene el centro del vano
        m = (a + b) / 2
        izq = max([c for c in cols if c <= m] or [blq["x"]])
        der = min([c for c in cols if c > m] or [blq["x"] + blq["w"]])
        if der - izq - 2 * holgura < L:
            if v["tipo"] == "ventana":
                continue          # no cabe entre columnas: se omite (las ventanas son de apoyo, no de acceso)
            L = der - izq - 2 * holgura
        a2 = min(max(a, izq + holgura), der - holgura - L)
        v = dict(v, a=round(a2, 3), b=round(a2 + L, 3))
        fuera.append(v)
    return fuera


def _puerta(seg, ancho, cuarto, tipo="puerta"):
    eje, c, i, f = seg
    ancho = min(ancho, f - i - 0.2)
    if f - i > ancho + 1.2:
        a = i + 0.25
    else:
        a = (i + f - ancho) / 2
    return dict(tipo=tipo, eje=eje, c=round(c, 3), a=round(a, 3), b=round(a + ancho, 3),
                cuarto=cuarto["n"], cx=cuarto["x"] + cuarto["w"] / 2, cy=cuarto["y"] + cuarto["d"] / 2)


def distribuir(blq, nivel, corriente, piso_idx=0):
    cuartos = []
    _lay((blq["x"], blq["y"], blq["w"], blq["d"]), nivel["zonas"], "y", False, cuartos, "", None)
    if blq.get("espejo"):
        # partido en espejo (cochera del otro lado): se reflejan los locales sobre el eje del bloque antes de
        # calcular puertas, ventanas y portones, así todo lo demás se deriva de la geometría ya reflejada
        for c in cuartos:
            c["x"] = round(2 * blq["x"] + blq["w"] - c["x"] - c["w"], 3)
    hojas = [c for c in cuartos if not c["contenedor"]]
    vanos = []
    big = max(blq["w"], blq["d"]) > 40
    # puertas interiores
    habit = blq.get("uso") == "habitacional"
    ABIERTO = ("social", "cocina", "circ")
    # naves industriales: el área de producción es la circulación de la nave. Antes los locales de servicio buscaban
    # otro local de servicio (vestidores -> mantenimiento -> producción) y los andenes de carga quedaban sin paso a la
    # nave (muro ciego entre andenes y producción); ahora todo abre al área de producción y ésta no lleva puerta propia
    industrial = blq.get("uso") == "industrial" and any(h_["t"] == "grande" for h_ in hojas)
    for i, r in enumerate(hojas):
        if r["t"] in ("circ", "escalera") and "Elevador" not in r["n"]:
            continue
        if industrial and r["t"] == "grande":
            continue
        if r["t"] == "ext" and "Cochera" not in r["n"]:
            if industrial:
                for o in hojas:
                    seg = vecinos(r, o) if o["t"] == "grande" else None
                    if seg:
                        # andén abierto al piso de la nave (franja de maniobra de montacargas), 80 % del muro común
                        eje, c, i0, f0 = seg
                        an, m = (f0 - i0) * 0.8, (i0 + f0) / 2
                        vanos.append(dict(tipo="vano", eje=eje, c=round(c, 3), a=round(m - an / 2, 3),
                                          b=round(m + an / 2, 3), cuarto=r["n"]))
                        break
            continue
        pri = PRIORIDAD.get(r["t"], PRIORIDAD["default"])
        if industrial:
            pri = ["grande"] + [p_ for p_ in pri if p_ != "grande"]
        if r["t"] == "ext":
            pri = ["circ", "social", "servicio", "cocina"]
        if "Elevador" in r["n"]:
            pri = ["circ"]
        dependiente = "Vestidor" in r["n"] or ("principal" in r["n"] and r["t"] == "humedo")
        mejor, rank, obj = None, 99, None
        for j, o in enumerate(hojas):
            if i == j or o["unidad"] != r["unidad"] or o["t"] == "escalera":
                continue
            if o["t"] == "ext" and r["t"] != "grande":
                continue
            seg = vecinos(r, o)
            if not seg:
                continue
            k = pri.index(o["t"]) if o["t"] in pri else len(pri) + 3
            if dependiente and "principal" in o["n"] and o["t"] == "privado":
                k = -1
            if k < rank:
                mejor, rank, obj = seg, k, o
        if not mejor:
            continue
        if habit and r["t"] in ABIERTO and obj["t"] in ABIERTO:
            eje, c, i0, f0 = mejor
            ancho = min(f0 - i0 - 0.4, corriente.get("vano_max", 2.4) if "social" in (r["t"], obj["t"]) else 1.2)
            m = (i0 + f0) / 2
            vanos.append(dict(tipo="vano", eje=eje, c=round(c, 3), a=round(m - ancho / 2, 3), b=round(m + ancho / 2, 3),
                              cuarto=r["n"]))
        elif "Elevador" in r["n"] and blq.get("sistema") == "marcos" and (mejor[0] == "h") == (r["w"] >= r["d"]) \
                and mejor[3] - mejor[2] >= 2.2:
            # una puerta corrediza de 1.00 m al centro de cada cabina (mismo reparto que planos._escalera). Antes el cubo
            # tenía una sola puerta abatible en la primera cabina y la segunda quedaba sin acceso
            eje, c, i0, f0 = mejor
            L_ = r["w"] if eje == "h" else r["d"]
            o_, n_ = (r["x"] if eje == "h" else r["y"]), max(1, int(L_ // 2.2))
            for k_ in range(n_):
                m = o_ + L_ * (k_ + 0.5) / n_
                vanos.append(dict(tipo="puerta", elevador=True, eje=eje, c=round(c, 3), a=round(m - 0.5, 3), b=round(m + 0.5, 3),
                                  cuarto=r["n"], cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
        else:
            an_ = ANCHO_PUERTA.get(r["t"], 0.9) * (2 if big and r["t"] == "humedo" else 1)
            if industrial and obj["t"] == "grande":
                an_ = max(an_, 1.2)      # doble hoja hacia la nave (paso de carros y montacargas manuales)
            vanos.append(_puerta(mejor, an_, r))
    # circulaciones contiguas se comunican (vestíbulo-pasillo, acceso-vestíbulo)
    for i, r in enumerate(hojas):
        if r["t"] != "circ":
            continue
        for j, o in enumerate(hojas):
            if j > i and o["t"] == "circ" and o["unidad"] == r["unidad"]:
                seg = vecinos(r, o)
                if seg:
                    eje, c, i0, f0 = seg
                    m = (i0 + f0) / 2; an = min(1.5, f0 - i0 - 0.3)
                    vanos.append(dict(tipo="vano" if habit else "puerta", eje=eje, c=round(c, 3), a=round(m - an / 2, 3),
                                      b=round(m + an / 2, 3), cuarto=r["n"], cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
    # cocina abierta al comedor en vivienda
    if habit:
        for r in hojas:
            if r["t"] != "cocina":
                continue
            for o in hojas:
                if o["t"] == "social" and o["unidad"] == r["unidad"]:
                    seg = vecinos(r, o)
                    if seg and not any(v["eje"] == seg[0] and abs(v["c"] - seg[1]) < EPS and v["b"] > seg[2] and v["a"] < seg[3] for v in vanos):
                        eje, c, i0, f0 = seg
                        m = (i0 + f0) / 2; an = min(corriente.get("vano_max", 2.4) * 0.75, f0 - i0 - 0.6)
                        vanos.append(dict(tipo="vano", eje=eje, c=round(c, 3), a=round(m - an / 2, 3), b=round(m + an / 2, 3), cuarto=r["n"]))
    # escaleras abiertas hacia la circulación (sin puerta)
    for r in hojas:
        if r["t"] != "escalera" or "Elevador" in r["n"]:
            continue
        # si la escalera colinda con una circulación, abre sólo a ella (no desemboca en recámaras ni estancias
        # cerradas, y evita un borde abierto sin barandal hacia un local habitable)
        tipos = ("circ", "social", "grande")
        if any(o is not r and o["unidad"] == r["unidad"] and o["t"] == "circ" and vecinos(r, o) for o in hojas):
            tipos = ("circ",)
        for o in hojas:
            if o is r or o["unidad"] != r["unidad"] or o["t"] not in tipos:
                continue
            seg = vecinos(r, o)
            if seg:
                eje, c, i0, f0 = seg
                vanos.append(dict(tipo="vano", eje=eje, c=round(c, 3), a=round(i0 + 0.15, 3), b=round(f0 - 0.15, 3),
                                  cuarto=r["n"]))
    # acceso a cada unidad (depto, habitación) desde la circulación común
    unidades = {c["unidad"] for c in hojas if c["unidad"] is not None}
    for u in unidades:
        mejores = []
        for r in hojas:
            if r["unidad"] != u:
                continue
            for o in hojas:
                if o["unidad"] is None and o["t"] in ("circ",):
                    seg = vecinos(r, o)
                    if seg:
                        pr = {"circ": 0, "social": 1, "privado": 2}.get(r["t"], 5)
                        mejores.append((pr, seg, r))
        if mejores:
            mejores.sort(key=lambda m: m[0])
            vanos.append(_puerta(mejores[0][1], 1.0, mejores[0][2]))
        else:   # unidad que abre directo al exterior (villas, cabañas)
            col_ = set(blq.get("colindancias", []))
            cand = []
            for r in hojas:
                if r["unidad"] != u:
                    continue
                for lado, eje, c, i0, f0 in bordes_ext(r, blq):
                    if lado not in col_ and f0 - i0 > 1.4:
                        pr = {"S": 0, "N": 1}.get(lado, 2) + {"privado": 0, "circ": 0, "social": 0}.get(r["t"], 3)
                        cand.append((pr, lado, eje, c, i0, f0, r))
            if cand:
                cand.sort(key=lambda t: t[0])
                _, lado, eje, c, i0, f0, r = cand[0]
                m = (i0 + f0) / 2
                vanos.append(dict(tipo="puerta_ext", eje=eje, c=c, a=round(m - 0.5, 3), b=round(m + 0.5, 3), lado=lado,
                                  cuarto=r["n"], cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
    # vanos al exterior
    col = set(blq.get("colindancias", []))
    # vivienda: la zona social de planta baja sale al patio posterior por un cancel corredizo (antes ninguna casa
    # tenía puerta al patio: el jardín y el tanque de gas quedaban sin acceso)
    import math as _m
    patio = piso_idx == 0 and blq.get("z0", 0) == 0 and blq.get("uso") == "habitacional" and len(blq["niveles"]) <= 3
    # el cancel al patio va en la sala o el comedor (antes tomaba el primer local social: en el partido sala_frente de
    # lotes amplios caía en el despacho y el comedor y la cocina quedaban sin salida al jardín)
    patio_n = None
    if patio:
        soc = [r for r in hojas if r["t"] == "social" and any(e[0] == "N" and e[4] - e[3] >= 2.4
                                                                for e in bordes_ext(r, blq) if e[0] not in col)]
        pref = [r for r in soc if "Sala" in r["n"] or "Comedor" in r["n"]]
        patio_n = (pref or soc or [dict(n=None)])[0]["n"]
    for r in hojas:
        ext = [e for e in bordes_ext(r, blq) if e[0] not in col]
        if r["t"] == "ext" and not any(e[0] == "S" for e in ext) and "Cochera" not in r["n"]:
            ops = [(vecinos(r, o), o) for o in hojas if o["t"] == "circ" and o["unidad"] == r["unidad"]]
            ops = [(sg, o) for sg, o in ops if sg]
            if ops:
                (eje, c, i0, f0), o = max(ops, key=lambda t: t[0][3] - t[0][2])
                an = (f0 - i0) * 0.8
                m = (i0 + f0) / 2
                vanos.append(dict(tipo="porton", eje=eje, c=c, a=round(m - an / 2, 3), b=round(m + an / 2, 3),
                                  lado=None, cuarto=r["n"], vidrio=True))
                continue
        if r["t"] == "ext":
            frente = [e for e in ext if e[0] == "S"] or ext
            if frente:
                lado, eje, c, i, f = frente[0]
                L = f - i
                vid = "Local" in r["n"] or "Tienda" in r["n"] or "Terraza" in r["n"]
                if "Cochera doble" in r["n"]:
                    # dos portones con columna central (apoyo de la trabe de carga)
                    m = (i + f) / 2
                    an = min(2.6, (L - 0.8) / 2)
                    for a, b in ((m - 0.2 - an, m - 0.2), (m + 0.2, m + 0.2 + an)):
                        vanos.append(dict(tipo="porton", eje=eje, c=c, a=round(a, 3), b=round(b, 3), lado=lado,
                                          cuarto=r["n"], vidrio=False))
                    continue
                if industrial and ("Andén" in r["n"] or "Andenes" in r["n"]):
                    # andenes: cortinas de 3.00 x 3.50 m a cada 4.50 m (una por cajón de tráiler) en lugar de un solo
                    # vano corrido de todo el frente, que no tiene cierre ni rampa niveladora
                    # en naves de acero van en los claros entre columnas de fachada (cabezales): dos cortinas por
                    # claro de 8 m a 4.00 m entre ejes, a 0.50 m mínimo de cada columna o muro
                    cols_ = [x_ for x_ in cabezales(blq) if i - EPS <= x_ <= f + EPS]
                    cortes = sorted(set([i, f] + cols_))
                    for t0, t1 in zip(cortes, cortes[1:]):
                        k_ = int((t1 - t0 - 1.0 + 1.0) // 4.0)     # 3.00 m de cortina + 1.00 m de macizo por cada una
                        if k_ < 1:
                            continue
                        paso = (t1 - t0) / k_
                        for q_ in range(k_):
                            mq = t0 + paso * (q_ + 0.5)
                            vanos.append(dict(tipo="porton", eje=eje, c=c, a=round(mq - 1.5, 3), b=round(mq + 1.5, 3),
                                              lado=lado, cuarto=r["n"], vidrio=False, anden=True))
                    continue
                ancho = min(L - 0.4, 3.0 if "Cochera" in r["n"] and L < 6 else L * 0.8)
                a = (i + f - ancho) / 2
                vanos.append(dict(tipo="porton", eje=eje, c=c, a=round(a, 3), b=round(a + ancho, 3),
                                  lado=lado, cuarto=r["n"], vidrio=vid))
            continue
        if r["t"] not in VENTANA_T and r["t"] != "circ":
            continue
        for lado, eje, c, i, f in ext:
            L = f - i
            if L < 1.0:
                continue
            if r["t"] == "humedo":
                ancho = min(0.8, L - 0.3)
            elif r["t"] == "circ":
                ancho = min(1.2, L * 0.3)
                if not ("Lobby" in r["n"] or "Vestíbulo" in r["n"] or "Acceso" in r["n"] or "Recepción" in r["n"]):
                    continue
                if lado == "S":
                    vanos.append(dict(tipo="puerta_ext", eje=eje, c=c, a=round((i + f) / 2 - 0.6, 3),
                                      b=round((i + f) / 2 + 0.6, 3), lado=lado, cuarto=r["n"],
                                      cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
                    continue
            else:
                ancho = max(0.8, min(L - 0.6, L * corriente["ventana"] * (1.25 if r["t"] == "social" else 1)))
                # iluminación natural mínima: 17.5 % del área del local (ventana de 1.45 m de alto)
                n_fach = sum(1 for e_ in ext if e_[4] - e_[3] >= 1.0)
                req = 0.175 * r["w"] * r["d"] / 1.45 / max(1, n_fach) + 0.05
                ancho = max(ancho, min(L - 0.6, req))
            if patio and r["t"] == "social" and r["n"] == patio_n and lado == "N" and L >= 2.4:
                # ancho justo para el 17.5 % de iluminación con hoja de 2.10 m (mínimo 1.80 m): un cancel más ancho
                # quita longitud de muro en la dirección X, que suele ser la crítica por sismo en lotes angostos
                an = min(L - 0.6, max(1.8, _m.ceil((0.175 * r["w"] * r["d"] / 2.0 + 0.05) * 20) / 20))
                cen = (i + f) / 2
                vanos.append(dict(tipo="puerta_ext", eje=eje, c=c, a=round(cen - an / 2, 3), b=round(cen + an / 2, 3),
                                  lado=lado, cuarto=r["n"], vidrio=True, corrediza=True,
                                  cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
                patio = False
                continue
            # ventanas repartidas en claros grandes
            n = max(1, int(L // 9)) if L > 12 else 1
            paso = L / n
            for k in range(n):
                cen = i + paso * (k + 0.5)
                aw = min(ancho / n if n > 1 else ancho, paso - 0.6)
                for a_, b_ in _sin_columna(blq, eje, cen - aw / 2, cen + aw / 2, i, f):
                    vanos.append(dict(tipo="ventana", eje=eje, c=c, a=round(a_, 3),
                                      b=round(b_, 3), lado=lado, cuarto=r["n"],
                                      alta=r["t"] == "humedo"))
    # acceso principal al bloque si nada da al frente
    if piso_idx == 0 and blq.get("z0", 0) == 0 and not any(v["tipo"] in ("porton", "puerta_ext") and v.get("lado") == "S" for v in vanos):
        frente = [r for r in hojas if abs(r["y"] - blq["y"]) < EPS and r["t"] in ("circ", "social", "grande")]
        if not frente:
            frente = [r for r in hojas if abs(r["y"] - blq["y"]) < EPS and r["t"] not in ("tecnico", "almacen")]
        if frente:
            r = max(frente, key=lambda q: q["w"])
            cx = r["x"] + r["w"] / 2
            vanos = [v for v in vanos if not (v["eje"] == "h" and abs(v["c"] - blq["y"]) < EPS
                                               and v["a"] < cx + 1 and v["b"] > cx - 1)]
            vanos.append(dict(tipo="puerta_ext", eje="h", c=blq["y"], a=round(cx - 1.0, 3), b=round(cx + 1.0, 3),
                              lado="S", cuarto=r["n"], cx=cx, cy=r["y"] + r["d"] / 2, personal=industrial))
    if industrial and piso_idx == 0:
        # salidas de emergencia de la nave en los muros laterales (NOM-002-STPS: recorrido a una salida <= 40 m);
        # antes sólo se salía por los andenes o por los vestidores
        for r in hojas:
            if r["t"] != "grande":
                continue
            for lado, eje, c, i, f in bordes_ext(r, blq):
                if lado not in ("O", "E") or lado in col or f - i < 6:
                    continue
                n_s = max(1, int((f - i) // 40) + 1)
                for k in range(n_s):
                    cen = i + (f - i) * (k + 0.5) / n_s
                    a_, b_ = cen - 0.6, cen + 0.6
                    vanos = [v for v in vanos if not (v["eje"] == eje and abs(v["c"] - c) < EPS and v["a"] < b_ + 0.3
                                                       and v["b"] > a_ - 0.3)]
                    vanos.append(dict(tipo="puerta_ext", eje=eje, c=c, a=round(a_, 3), b=round(b_, 3), lado=lado,
                                      cuarto=r["n"], emergencia=True, cx=r["x"] + r["w"] / 2, cy=r["y"] + r["d"] / 2))
    vanos = librar_columnas(blq, hojas, vanos)
    vanos = librar_cabezales(blq, vanos)
    vanos += conectar(hojas, vanos, blq, piso_idx)
    for c in cuartos:
        c["area"] = round(c["w"] * c["d"], 2)
        c["piso"] = piso_idx
        c["ultimo"] = piso_idx == len(blq["niveles"]) - 1
    return cuartos, vanos


COLUMNA_LIBRE = 0.35     # medio ancho de macizo que se deja a cada lado del eje de una columna en fachada (C ≤ 60 cm)


def _sin_columna(blq, eje, a, b, i, f):
    """Tramos de ventana que no cruzan una columna de fachada. En edificios de marcos con ejes fijados por el programa
    (blq["ejes_x"/"ejes_y"]) la columna de medio departamento cae al centro de la sala-comedor: antes la ventana
    de 2.75 m pasaba por encima de la columna de 50 cm en ambas fachadas. Ahora la ventana se parte en dos hojas
    con un macizo de 0.70 m centrado en el eje, conservando el ancho total de vidrio dentro del local (i, f)."""
    if blq.get("sistema") != "marcos":
        return [(a, b)]
    ejes_ = blq.get("ejes_x") if eje == "h" else blq.get("ejes_y")
    if not ejes_:
        return [(a, b)]
    o = blq["x"] if eje == "h" else blq["y"]
    cols = [o + e for e in ejes_ if a - COLUMNA_LIBRE < o + e < b + COLUMNA_LIBRE]
    if not cols:
        return [(a, b)]
    xc = cols[0]
    lo, hi = i + 0.3, f - 0.3
    mitad = (b - a) / 2
    izq = (max(lo, xc - COLUMNA_LIBRE - mitad), xc - COLUMNA_LIBRE)
    der = (xc + COLUMNA_LIBRE, min(hi, xc + COLUMNA_LIBRE + mitad))
    # lo que no cabe de un lado se pasa al otro
    falta = mitad - (izq[1] - izq[0])
    der = (der[0], min(hi, der[1] + max(0.0, falta)))
    falta = mitad - (der[1] - der[0])
    izq = (max(lo, izq[0] - max(0.0, falta)), izq[1])
    return [t for t in (izq, der) if t[1] - t[0] >= 0.6]


def ejes_columnas(blq):
    """Ejes (X, Y) absolutos de las columnas de un bloque de marcos, los mismos que estructura.predimensionar; None si no
    hay marcos con ejes fijados por el programa."""
    if blq.get("sistema") != "marcos" or not blq.get("ejes_x") or not blq.get("ejes_y"):
        return None
    return [blq["x"] + e for e in blq["ejes_x"]], [blq["y"] + e for e in blq["ejes_y"]]


def columnas_en_vano(blq, v, medio=0.30):
    """Coordenadas (a lo largo del muro) de las columnas que caen dentro del vano v, con `medio` de holgura por lado."""
    ejes_ = ejes_columnas(blq)
    if not ejes_:
        return []
    largo, filas = ejes_ if v["eje"] == "h" else ejes_[::-1]
    if not any(abs(v["c"] - f) < COLUMNA_LIBRE for f in filas):
        return []
    return [k for k in largo if v["a"] - medio + 1e-6 < k < v["b"] + medio - 1e-6]


def librar_columnas(blq, hojas, vanos):
    """Saca de los vanos las columnas de la retícula estructural. Con 4 o 6 crujías el eje central coincide con el
    centro del lobby: antes la puerta principal y el paso lobby-pasillo quedaban con una columna de 55 cm en medio, y los
    aparadores y canceles de planta baja cruzaban columnas. Vidrio: se parte a los lados de la columna. Puertas y pasos:
    se recorren al entre-eje libre más cercano (accesos y pasos entre circulaciones, centrados en él)."""
    if not ejes_columnas(blq):
        return vanos
    out = []
    for n_, v in enumerate(vanos):
        vidrio = v["tipo"] == "ventana" or v.get("corrediza") or (v["tipo"] == "porton" and v.get("vidrio"))
        cols = columnas_en_vano(blq, v, COLUMNA_LIBRE if vidrio else 0.30)
        if not cols:
            out.append(v)
            continue
        if vidrio:
            tramos, cur = [], v["a"]
            for k in cols:
                tramos.append((cur, k - COLUMNA_LIBRE)); cur = k + COLUMNA_LIBRE
            tramos = [t for t in tramos + [(cur, v["b"])] if t[1] - t[0] >= 0.6]
            mayor = max(tramos, key=lambda t: t[1] - t[0], default=None)
            for t in tramos:
                q = dict(v, a=round(t[0], 3), b=round(t[1], 3))
                if v.get("corrediza") and t != mayor:
                    q["tipo"] = "ventana"; q.pop("corrediza")      # sólo el tramo mayor es cancel corredizo
                if v["tipo"] == "porton" and len(tramos) > 1 and t == min(tramos, key=lambda t_: t_[1] - t_[0]) \
                        and t[1] - t[0] >= 0.9:
                    q["acceso"] = True      # puerta de vidrio del local (antes AP-02 sólo mostraba aparador, sin entrada)
                out.append(q)
            continue
        # tramo de muro compartido por los locales que comunica el vano
        lim = [(r["x"], r["x"] + r["w"]) if v["eje"] == "h" else (r["y"], r["y"] + r["d"]) for r in hojas if _lados(r, v)]
        lo, hi = max(q[0] for q in lim) + 0.15, min(q[1] for q in lim) - 0.15
        ks = ejes_columnas(blq)[0 if v["eje"] == "h" else 1]
        centrar = v["tipo"] == "puerta_ext" or any(r["t"] == "circ" and r["n"] == v["cuarto"] and r["unidad"] is None for r in hojas)
        ancho, cen = v["b"] - v["a"], (v["a"] + v["b"]) / 2
        otros = [q for m_, q in enumerate(vanos) if m_ != n_ and q["eje"] == v["eje"] and abs(q["c"] - v["c"]) < EPS]
        ops = []
        for k0, k1 in zip(ks, ks[1:]):
            a_, b_ = max(lo, k0 + COLUMNA_LIBRE), min(hi, k1 - COLUMNA_LIBRE)
            an = min(ancho, b_ - a_)
            if an < min(ancho, 0.9):
                continue
            m = min(max((k0 + k1) / 2 if centrar else cen, a_ + an / 2), b_ - an / 2)
            choca = any(q["a"] < m + an / 2 + 0.05 and q["b"] > m - an / 2 - 0.05 for q in otros)
            ops.append((choca, round(ancho - an, 3), round(abs(m - cen), 3), -m, m, an))
        if not ops:
            out.append(v)            # sin lugar: lo reporta revision.revisar como error
            continue
        *_, m, an = min(ops)
        out.append(dict(v, a=round(m - an / 2, 3), b=round(m + an / 2, 3)))
    return out


def columnas_aparentes(blq):
    """Columnas de fachada del rasgo `estructura_aparente`, por lado: {"S": [centros], "N", "E", "O"} y sección `b`.
    En marcos son las columnas reales de la retícula (C-1), que sobresalen del paño; antes el render dibujaba postes de
    30 cm a cada w/8 que no coincidían con E-02, y AP-03 y Blender no los dibujaban."""
    from .estructura import ejes
    if blq["sistema"] == "marcos":
        ex = blq.get("ejes_x") or ejes(blq["w"], blq["claro_max"])
        ey = blq.get("ejes_y") or ejes(blq["d"], blq["claro_max"])
        b = blq.get("columna_b", 0.5)
    else:
        n = max(1, round(blq["w"] / 8))
        ex = [blq["w"] * k / n for k in range(n + 1)]
        ey, b = ejes(blq["d"], blq["claro_max"]), 0.40
    xs, ys = [round(blq["x"] + e, 3) for e in ex], [round(blq["y"] + e, 3) for e in ey]
    return dict(b=b, S=xs, N=xs, E=ys, O=ys)


def _lados(r, v):
    """¿El vano v está sobre un borde del cuarto r?"""
    if v["eje"] == "h":
        on = abs(r["y"] - v["c"]) < EPS or abs(r["y"] + r["d"] - v["c"]) < EPS
        return on and v["a"] < r["x"] + r["w"] - 0.05 and v["b"] > r["x"] + 0.05
    on = abs(r["x"] - v["c"]) < EPS or abs(r["x"] + r["w"] - v["c"]) < EPS
    return on and v["a"] < r["y"] + r["d"] - 0.05 and v["b"] > r["y"] + 0.05


def grafo(hojas, vanos):
    n = len(hojas)
    ady = {i: set() for i in range(n)}
    entradas = set()
    for v in vanos:
        lados = [i for i, r in enumerate(hojas) if _lados(r, v)]
        if v["tipo"] in ("puerta_ext", "porton") or (v["tipo"] == "ventana" and False):
            entradas.update(lados)
        for i in lados:
            for j in lados:
                if i != j:
                    ady[i].add(j)
    return ady, entradas


def alcanzables(hojas, vanos, piso_idx):
    ady, entradas = grafo(hojas, vanos)
    inicio = set(entradas)
    if piso_idx > 0 or not inicio:
        inicio |= {i for i, r in enumerate(hojas) if r["t"] == "escalera"}
    vistos, pila = set(inicio), list(inicio)
    while pila:
        i = pila.pop()
        for j in ady[i]:
            if j not in vistos:
                vistos.add(j); pila.append(j)
    return vistos


def conectar(hojas, vanos, blq, piso_idx):
    """Garantiza que todo espacio tenga acceso desde la entrada / escalera.
    Elige siempre la mejor conexión disponible (circulación antes que escalera o habitación)."""
    nuevos = []
    for _ in range(len(hojas)):
        vis = alcanzables(hojas, vanos + nuevos, piso_idx)
        aislados = [i for i in range(len(hojas)) if i not in vis]
        if not aislados:
            break
        opciones = []
        for i in aislados:
            r = hojas[i]
            for j in vis:
                o = hojas[j]
                if r["unidad"] is not None and o["unidad"] != r["unidad"] and o["t"] != "circ":
                    continue
                seg = vecinos(r, o)
                if seg:
                    pr = {"circ": 0, "social": 2, "privado": 3, "escalera": 6, "ext": 5}.get(o["t"], 4)
                    pr += 3 if r["t"] == "escalera" else 0
                    opciones.append((pr, seg, r))
        if not opciones:
            break
        opciones.sort(key=lambda t: t[0])
        pv = _puerta(opciones[0][1], 0.9, opciones[0][2])
        pv["auto"] = True
        nuevos.append(pv)
    return nuevos


# ------------------------------------------------------------------ rasgos de fachada con geometría compartida
PILOTIS_FONDO = 1.20       # vuelo de la marquesina de concreto al frente (m)
PILOTIS_FONDO_MARCOS = 1.50  # en edificios: deja 1.15 m libres entre columnas y fachada (con 1.20 m quedaban 0.85 m)
PILOTIS_DIAM = 0.30        # columnas circulares de concreto aparente (m)
PILOTIS_LOSA = 0.15        # peralte de la marquesina (m)


def pilotis(blq, vanos_pb, sep_max=4.0):
    """Marquesina de concreto a nivel de entrepiso sobre pilotis, al frente (sur) del bloque.

    Devuelve dict(x0, x1, fondo, losa, cols=[x centro...]) en coordenadas absolutas. Las columnas van en los
    extremos y en los macizos de la fachada de planta baja (nunca frente a un portón o una puerta), a no más de
    `sep_max` entre ejes; antes el render dibujaba postes sueltos que no cargaban nada y los planos los omitían.
    """
    x0, x1 = blq["x"], blq["x"] + blq["w"]
    r = PILOTIS_DIAM / 2
    huecos = sorted((v["a"], v["b"]) for v in vanos_pb if v.get("lado") == "S")
    cand, cur = [], x0
    for a, b in huecos:
        if a - cur >= PILOTIS_DIAM + 0.1:
            cand.append((cur + a) / 2)
        cur = max(cur, b)
    # Puertas y portones de cochera: ninguna columna frente a ellos (±0.15 m de holgura). Frente a un aparador de
    # local (portón con vidrio) o a una ventana sí puede ir una columna: queda 1.20 m delante del vidrio.
    prohib = sorted((v["a"] - r - 0.15, v["b"] + r + 0.15) for v in vanos_pb
                    if v.get("lado") == "S" and (v["tipo"] in ("puerta_ext", "puerta")
                                                 or (v["tipo"] == "porton" and not v.get("vidrio"))))

    def libre(c):
        for a, b in prohib:
            if a < c < b:
                return a if c - a <= b - c else b
        return c

    fondo = PILOTIS_FONDO_MARCOS if blq.get("sistema") == "marcos" else PILOTIS_FONDO
    if blq.get("sistema") == "marcos" and huecos and all(
            any(abs(a + b2 - x0 - x1) < 0.05 and abs(b + a2 - x0 - x1) < 0.05 for a2, b2 in huecos) for a, b in huecos):
        # planta baja simétrica: columnata de claros iguales con el acceso al centro de un claro. Antes el reparto
        # recorría sólo una columna para librar la puerta y la columnata quedaba asimétrica respecto al eje
        n0 = max(1, math.ceil((x1 - x0 - 2 * r) / sep_max - 1e-9))
        for n in (n0, n0 + 1):
            cs = [x0 + r + (x1 - x0 - 2 * r) * k / n for k in range(n + 1)]
            if not any(a < c < b for c in cs for a, b in prohib):
                return dict(x0=x0, x1=x1, fondo=fondo, losa=PILOTIS_LOSA, diam=PILOTIS_DIAM, cols=[round(c, 3) for c in cs])
    if blq.get("sistema") == "marcos":
        # planta baja asimétrica (p. ej. acceso del lobby fuera del centro): columnata de claros iguales que libra
        # puertas. Antes el reparto por macizos dejaba claros de 2.47 a 3.63 m sin ritmo en una fachada de 36 m
        # (Torre Cinco Puntos), lo que rompe el orden de la columnata; la marquesina sigue con claros ≤ sep_max
        n0 = max(1, math.ceil((x1 - x0 - 2 * r) / sep_max - 1e-9))
        for n in range(n0, n0 + 4):
            cs = [x0 + r + (x1 - x0 - 2 * r) * k / n for k in range(n + 1)]
            if not any(a < c < b for c in cs for a, b in prohib):
                return dict(x0=x0, x1=x1, fondo=fondo, losa=PILOTIS_LOSA, diam=PILOTIS_DIAM, cols=[round(c, 3) for c in cs])
    cols = [x0 + r, x1 - r]
    for _ in range(40):
        cols.sort()
        gaps = [(cols[i + 1] - cols[i], i) for i in range(len(cols) - 1)]
        g, i = max(gaps)
        if g <= sep_max:
            break
        mid = (cols[i] + cols[i + 1]) / 2
        dentro = [c for c in cand if cols[i] + 0.8 < c < cols[i + 1] - 0.8]
        if dentro:
            cols.append(min(dentro, key=lambda c: abs(c - mid)))
            continue
        # Sin macizo cerca del centro del claro (p. ej. aparadores corridos de locales comerciales en edificios):
        # antes el ciclo se detenía y la marquesina de 15 cm quedaba con claros de ~14 m sobre dos o tres pilotis,
        # lo que no es construible. Ahora la columna va al centro del claro, recorrida fuera de puertas y portones.
        c = libre(mid)
        if not (cols[i] + 0.8 < c < cols[i + 1] - 0.8):
            break
        cols.append(c)
    return dict(x0=x0, x1=x1, fondo=fondo, losa=PILOTIS_LOSA, diam=PILOTIS_DIAM,
                cols=[round(c, 3) for c in sorted(cols)])


# Pérgola posterior de madera: vigas de 8 x 18 cm @ 60 cm con su cara superior a +2.88 (desplantadas a +2.70) que
# vuelan 2.50 m desde la fachada norte y se apoyan en una viga madrina de 10 x 25 cm sobre postes de 20 x 20 cm a no
# más de 3.60 m entre ejes. Una sola geometría para render, Blender, AP-03 y A-05. Antes la pérgola corría todo el
# ancho del bloque sobre sólo dos postes en los extremos y sin madrina: en un edificio de 36 m de frente quedaba un
# claro de madera de ~35 m que no es construible (y en casas de 12–16 m, claros de 12–15 m).
PERGOLA_FONDO = 2.50
PERGOLA_Z = 2.70
PERGOLA_VIGA = 0.18
PERGOLA_SEP = 0.60
PERGOLA_POSTE = 0.20
PERGOLA_MADRINA = 0.25          # peralte de la viga madrina (ancho 0.10 m), bajo las vigas
PERGOLA_CLARO_MAX = 3.60        # claro máximo entre postes para la madrina de madera


def postes_pergola(x0, w, poste=PERGOLA_POSTE, claro_max=PERGOLA_CLARO_MAX):
    """Posiciones (cara poniente) de los postes de la pérgola: uno en cada extremo y los intermedios repartidos a
    claros iguales ≤ claro_max entre ejes."""
    a, b = x0 + 0.2, x0 + w - 0.2 - poste
    n = max(1, int(-(-(b - a) // claro_max)))      # número de claros
    return [round(a + (b - a) * k / n, 3) for k in range(n + 1)]


def postes_porche(px0, px1, vanos=(), poste=PERGOLA_POSTE, claro_max=PERGOLA_CLARO_MAX):
    """Postes (cara poniente, x absoluta) del porche de la fachada principal: uno en cada extremo y los intermedios a
    claros iguales <= claro_max; un poste intermedio que caiga frente a una puerta o un portón de cochera de la
    fachada sur se recorre a la jamba más cercana para no estorbar el paso. Antes el porche llevaba sólo dos postes en los extremos:
    en edificios cubría ~19 m de frente con un solo claro de madera, y en casas hasta 8–9 m."""
    a, b = px0, px1 - poste
    if b <= a:
        return [round(a, 3)]
    n = max(1, int(-(-(b - a) // claro_max)))
    xs = [a + (b - a) * k / n for k in range(n + 1)]
    # se evitan puertas y portones de cochera; frente a un aparador (portón de vidrio de local comercial) el poste no
    # estorba el paso y se queda en su lugar para no dejar un claro de 10 m sobre el aparador
    pasos = [(v["a"], v["b"]) for v in vanos if v.get("lado") == "S" and
             (v.get("tipo") in ("puerta_ext", "puerta") or (v.get("tipo") == "porton" and not v.get("vidrio")))]
    for i in range(1, len(xs) - 1):
        for va, vb in pasos:
            if xs[i] + poste > va - 0.05 and xs[i] < vb + 0.05:
                izq, der = va - 0.05 - poste, vb + 0.05
                cands = [c for c in (izq, der) if a + 0.3 <= c <= b - 0.3]
                if cands:
                    xs[i] = min(cands, key=lambda c: abs(c - xs[i]))
    return sorted({round(x, 3) for x in xs})


def porche(blq, vanos):
    """Porche de la fachada principal en coordenadas absolutas (del acceso al extremo libre); None si no hay acceso al sur.
    `z` es el lecho bajo de la cubierta (las vigas miden 0.18 m). En casas es 2.55 m; en plantas bajas altas pasa por
    encima de la puerta y los aparadores: antes quedaba también a 2.55 m y en edificios (planta baja de 4.50 m, vanos de
    3.60 m) la cubierta cruzaba el vidrio de los locales y la hoja de la puerta principal."""
    pe = next((v for v in vanos if v["tipo"] == "puerta_ext" and v.get("lado") == "S"), None)
    if pe is None:
        return None
    x, w, h = blq["x"], blq["w"], blq["niveles"][0]["h"]
    px0 = max(x, pe["a"] - 0.6)
    px1 = x + w if (x + w) - pe["b"] < w / 2 else min(x + w, pe["b"] + 3.0)
    z, fondo = 2.55, 1.8
    if blq.get("sistema") == "marcos":
        fondo = 1.5                # con 1.80 m los postes de edificios invadían 0.30 m el pasillo de autos de AP-01
    if blq.get("sistema") == "marcos" and h >= 4.0:
        z = max(z, round(min(h - 0.9 + 0.10 + 0.18, h - 0.30), 2))
    return dict(x0=round(px0, 3), x1=round(px1, 3), fondo=fondo, z=z, postes=postes_porche(px0, px1, vanos))


def huecos_losa(cuartos):
    """Cubos de escalera y de elevadores: huecos en la losa de los edificios de marcos."""
    return [c for c in cuartos if not c["contenedor"] and c["t"] == "escalera"]


def muros_cortante(lays, e=0.25, minimo=1.20):
    """Muros de concreto del núcleo: lados de los cubos de escalera y elevadores que quedan libres de puertas y pasos en
    TODOS los niveles (muro continuo desde la cimentación), en tramos >= `minimo`. Devuelve [(eje, c, a, b, e)]."""
    segs = []
    for c in huecos_losa(lays[-1][0]):
        for eje, cc, a, b in (("h", c["y"], c["x"], c["x"] + c["w"]), ("h", c["y"] + c["d"], c["x"], c["x"] + c["w"]),
                              ("v", c["x"], c["y"], c["y"] + c["d"]), ("v", c["x"] + c["w"], c["y"], c["y"] + c["d"])):
            ocup = sorted((v["a"], v["b"]) for _, va in lays for v in va
                          if v["eje"] == eje and abs(v["c"] - cc) < 0.05 and v["b"] > a and v["a"] < b)
            cur = a
            for va_, vb_ in ocup + [(b, b)]:
                if va_ - cur >= minimo:
                    s = (eje, round(cc, 3), round(cur, 3), round(va_, 3), e)
                    if s not in segs:
                        segs.append(s)
                cur = max(cur, vb_)
    return segs


def pergola(blq):
    """Geometría de la pérgola posterior en coordenadas absolutas (x a lo ancho, y hacia el fondo). En plantas bajas
    altas de marcos (4.50 m) las vigas van al nivel del cabezal de ventanas y canceles (h - 0.80 m): antes quedaban a
    2.70 m y cruzaban los vidrios de la fachada norte (gimnasio y salón de usos múltiples)."""
    h = blq["niveles"][0]["h"]
    z = round(max(PERGOLA_Z, h - 0.8), 2) if blq.get("sistema") == "marcos" and h >= 4.0 else PERGOLA_Z
    x0, w, y1 = blq["x"], blq["w"], blq["y"] + blq["d"]
    postes = postes_pergola(x0, w)
    claro = max((b - a for a, b in zip(postes, postes[1:])), default=0.0)
    return dict(x0=x0, x1=x0 + w, y0=y1, y1=y1 + PERGOLA_FONDO, z=z, viga=PERGOLA_VIGA, ancho_viga=0.08,
                vigas=[round(x0 + k * PERGOLA_SEP, 3) for k in range(int(w / PERGOLA_SEP))],
                postes=postes, claro=round(claro, 2), madrina=PERGOLA_MADRINA,
                y_poste=round(y1 + PERGOLA_FONDO - 0.3, 3), poste=PERGOLA_POSTE)


def altura_pretil(cubierta):
    """Altura del pretil sobre la losa de azotea según la cubierta de la corriente: una sola fuente para fachadas,
    cortes, azotea, render, Blender y presupuesto (antes A-06, A-03 y el presupuesto usaban 0.60 m mientras
    AP-03, A-05 y los renders dibujaban 1.10 m en azoteas con pretil alto, p. ej. Art Déco o colonial)."""
    return 0.6 if cubierta == "plana" else (1.1 if cubierta == "plana_pretil" else 0.0)


PARTELUZ_SEP = 0.35          # celosía: lamas de 8 cm
# parteluces de 15 cm: a 0.35 m tapaban 43 % del vano de cada ventana; a 0.60 m tapan 25 %
PARTELUZ_SEP_V = 0.60


def parteluces(blq, celosia=False, vanos=None):
    """Parteluces (o celosía) de la fachada principal en planta alta, en coordenadas absolutas: una sola geometría
    para render, AP-03, A-05 y Blender (antes Blender usaba otro arranque, separación, número y sección).
    Con `vanos` (los de planta alta) el arranque se ajusta para no partir una ventana sur: si el 55 % del frente cae
    dentro de una ventana, la celosía arranca 0.10 m antes de su jamba poniente y la cubre completa (antes arrancaba
    a media ventana y dejaba una parte filtrada y otra expuesta al sol)."""
    x0, w = blq["x"], blq["w"]
    sep = PARTELUZ_SEP if celosia else PARTELUZ_SEP_V
    n = int(w * 0.4 / sep)
    ini = x0 + 0.55 * w
    fin = ini + (n - 1) * sep
    for v in (vanos or []):
        if v.get("lado") == "S" and v["a"] < ini < v["b"] and v["a"] - 0.10 > x0 + 0.15:
            ini = v["a"] - 0.10
            n = int(round((fin - ini) / sep)) + 1
            break
    # mismo criterio al terminar: si el último parteluz cae dentro de una ventana sur, se prolonga hasta cubrirla completa
    # (o se corta antes de su jamba si no cabe junto al paño oriente)
    ancho = 0.08 if celosia else 0.15
    for v in (vanos or []):
        ult = ini + (n - 1) * sep
        if v.get("lado") == "S" and v["a"] < ult + ancho < v["b"]:
            m = math.ceil((v["b"] + 0.10 - ancho - ini) / sep) + 1
            if ini + (m - 1) * sep + ancho > x0 + w - 0.30:
                m = math.floor((v["a"] - 0.10 - ancho - ini) / sep) + 1
            n = max(1, m)
            break
    return dict(xs=[round(ini + k * sep, 3) for k in range(n)],
                ancho=ancho, y0=0.35, y1=0.10)     # y0/y1: distancia hacia la calle desde el paño


VOLADO_FONDO = 1.60
VOLADO_PERALTE = 0.35


def volado(blq, rasgos=(), vanos=None):
    """Losa en volado (visera) de la fachada principal al nivel de azotea, en coordenadas absolutas: una sola
    geometría para render, AP-03, A-05 y Blender. Cubre desde 0.30 m antes del paño poniente hasta el 65 % del
    frente, pero si hay parteluces o celosía se detiene 0.20 m antes del primero (antes la losa atravesaba los
    parteluces entre el 55 y el 65 % del frente, y AP-03 no dibujaba el volado).
    Si el bloque colinda al poniente (lotes de 9 y 10 m sin restricción lateral) la losa no rebasa el lindero (x = 0):
    antes salía siempre 0.30 m del paño y en esos lotes invadía 0.175 m el predio vecino."""
    x0, w = blq["x"], blq["w"]
    x1 = x0 + 0.65 * w
    if ejes_columnas(blq):
        # en marcos la losa remata en un eje de columnas (antes terminaba a medio claro, sin trabe donde anclarse)
        x1 = min(ejes_columnas(blq)[0][1:], key=lambda k: abs(k - x1)) + 0.30
    if "parteluces" in rasgos or "celosia" in rasgos:
        x1 = min(x1, parteluces(blq, "celosia" in rasgos, vanos)["xs"][0] - 0.20)
    xa = x0 - 0.30
    if "O" in blq.get("colindancias", []):
        xa = max(xa, 0.0)
    return dict(x0=round(xa, 3), x1=round(x1, 3), fondo=VOLADO_FONDO, peralte=VOLADO_PERALTE)


def jardinera(blq, vanos_pb):
    """Tramo (a, b) de la jardinera de fachada principal: el paño de planta baja más ancho libre de vanos sur (±0.30 m),
    o None si mide menos de 1.00 m (misma regla que render, A-05 y presupuesto, que en ese caso no la dibujan ni la
    cuantifican)."""
    ocup = sorted((v["a"] - 0.3, v["b"] + 0.3) for v in vanos_pb if v.get("lado") == "S")
    libres, cur = [], blq["x"]
    for a_, b_ in ocup:
        if a_ > cur:
            libres.append((cur, a_))
        cur = max(cur, b_)
    libres.append((cur, blq["x"] + blq["w"]))
    ja, jb = max(libres, key=lambda h_: h_[1] - h_[0])
    return (ja, jb) if jb - ja >= 1.0 else None


def muro_acento(blq, vanos_niveles):
    """Tramo (a, b) del muro de acento: el paño ciego más ancho de la fachada principal, libre de vanos sur de TODOS los
    niveles (±0.30 m), o None si mide menos de 0.90 m (misma regla que render, AP-03 y A-05, que en ese caso no lo
    dibujan). `vanos_niveles` es la lista de vanos de cada nivel."""
    ocup = sorted((v["a"] - 0.3, v["b"] + 0.3) for vs in vanos_niveles for v in vs if v.get("lado") == "S")
    libres, cur = [], blq["x"]
    for a_, b_ in ocup:
        if a_ > cur:
            libres.append((cur, a_))
        cur = max(cur, b_)
    libres.append((cur, blq["x"] + blq["w"]))
    ma, mb = max(libres, key=lambda h_: h_[1] - h_[0])
    return (ma, mb) if mb - ma >= 0.9 else None


def banda_corrida(vanos_nivel):
    """Tramo (a, b) de la banda corrida de cancelería en la fachada sur de un nivel superior, o None."""
    vs = [(v["a"], v["b"]) for v in vanos_nivel if v["tipo"] == "ventana" and v.get("lado") == "S"]
    if len(vs) < 2:
        return None
    return min(a for a, _ in vs), max(b for _, b in vs)


# Muro cortina: en planta baja las ventanas de los locales habitables bajan su antepecho a un zoclo de 10 cm
# (cancel de piso a cerramiento) con el mismo cabezal de 2.35 m, de modo que cerramientos, castillos y cargas
# no cambian. En planta alta se conserva el antepecho de 0.90 m (protección contra caídas) y nunca aplica a
# cocina, lavandería, baños ni ventilas altas.
ANTEPECHO_CORTINA = 0.10
_SIN_CORTINA = ("COCINA", "LAVANDER", "BAÑO", "BODEGA", "COCHERA", "ESCALERA", "VESTIDOR")


def es_cortina(corr, piso_idx, v):
    return ("muro_cortina" in corr.get("rasgos", ()) and piso_idx == 0 and v.get("tipo") == "ventana"
            and not v.get("alta") and v.get("lado") and not any(s in str(v.get("cuarto", "")).upper() for s in _SIN_CORTINA))


def vuelo_alero(rasgos):
    """Vuelo de proyecto del alero de la cubierta inclinada según los rasgos: 0.90 m con `alero_amplio`, 0.15 m (sólo el
    canalón oculto en el remate) con `sin_alero` (corriente nórdica) y 0.60 m en los demás casos. Antes `sin_alero`
    se ignoraba y la cubierta nórdica salía con 0.60 m de alero en planos, render y presupuesto."""
    rasgos = rasgos or ()
    if "alero_amplio" in rasgos:
        return 0.9
    return 0.15 if "sin_alero" in rasgos else 0.6


def boveda_arcos_en_x(blq):
    """Cubierta curva (bóveda rebajada de lámina): los arcos salvan el lado corto del bloque y las generatrices corren
    a lo largo del lado largo, igual que el render (ridge_x = w >= d). True si el perfil curvo se ve en las fachadas
    sur/norte (arcos en x); False si se ve en las laterales oriente/poniente."""
    return blq["w"] < blq["d"]


def boveda_z(blq, al, flecha, x=None, y=None):
    """Altura de la bóveda sobre el nivel de arranque (lecho alto de la losa de azotea) en la coordenada absoluta x
    (si los arcos van en x) o y (si van en y); parábola con flecha `flecha` al centro y 0 en el borde del alero."""
    if boveda_arcos_en_x(blq):
        a, L, u = blq["x"] - al, blq["w"] + 2 * al, x
    else:
        a, L, u = blq["y"] - al, blq["d"] + 2 * al, y
    if u is None or L <= 0:
        return flecha
    t = min(1.0, max(0.0, (u - a) / L))
    return flecha * 4 * t * (1 - t)


def material_rasgo(materiales, claves, defecto):
    """Material de un rasgo según el texto de `materiales` del spec (el renglón que menciona alguna de `claves`).
    Antes la celosía y la pérgola se rotulaban y presupuestaban siempre de madera aunque el spec pidiera GRC o aluminio."""
    items = materiales if isinstance(materiales, (list, tuple)) else (materiales or "").split(";")
    for item in items:
        t = item.lower()
        if any(k in t for k in claves):
            for k, nombre in (("grc", "GRC prefabricado"), ("aluminio", "aluminio"), ("madera", "madera termotratada"),
                              ("concreto", "concreto"), ("acero", "acero")):
                if k in t:
                    return nombre
    return defecto


def alero(blq, defecto):
    """Vuelo del alero de la cubierta inclinada: el de `cubierta_ligera` (generar.py, 0.90 m con alero_amplio, 0.60 m
    sin él) que usan el ejecutivo, el presupuesto y la pluvial; `defecto` sólo para bloques sin cubierta ligera.
    Antes AP-03 (fachadas 0.60, corte 0.40), el render (0.40/0.90) y Blender (0.60) dibujaban vuelos distintos."""
    cl = blq.get("cubierta_ligera")
    return cl["alero"] if cl and cl.get("alero") is not None else blq.get("alero_cub", defecto)


# ---------------------------------------------------------------- cubierta inclinada irregular (deconstructivista)
# Un solo plano de lámina con doble pendiente: punto bajo en la esquina surponiente del alero y alto en la nororiente.
# Antes el render la modelaba como un cuadrilátero alabeado (no construible con lámina y separado de los muros), AP-03 y
# A-05 dibujaban un perfil que no correspondía al render, los cortes y A-04 la trataban como una agua y las bajadas
# pluviales iban al norte aunque la cubierta escurre al sur.
IRR_KY, IRR_KX = 0.75, 0.25      # parte del desnivel total que se gana de sur a norte y de poniente a oriente


def irregular_z(r, u, v):
    """Altura del plano sobre la losa de azotea; u = 0..1 de poniente a oriente y v = 0..1 de sur a norte, medidos
    entre bordes de alero. Va de 0.10 m (esquina SO) a r (esquina NE), igual que altura_cubierta."""
    return 0.1 + (r - 0.1) * (IRR_KY * v + IRR_KX * u)


def irregular_pend(blq, al, r):
    """Pendientes (sur, poniente) en fracción del plano único de la cubierta irregular."""
    return IRR_KY * (r - 0.1) / (blq["d"] + 2 * al), IRR_KX * (r - 0.1) / (blq["w"] + 2 * al)
