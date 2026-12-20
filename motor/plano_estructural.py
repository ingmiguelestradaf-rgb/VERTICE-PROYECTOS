"""Planos estructurales: cimentación y planta estructural tipo."""
from .dxf import ROJO, AMARILLO, VERDE, CIAN, MAGENTA, BLANCO, GRIS
from .estructura import letras


def capas(dx):
    dx.capa("E-EJES", ROJO, "CENTER"); dx.capa("E-COLUMNAS", AMARILLO); dx.capa("E-TRABES", CIAN)
    dx.capa("E-ZAPATAS", MAGENTA, "DASHED"); dx.capa("E-MUROS", BLANCO); dx.capa("E-CASTILLOS", AMARILLO)
    dx.capa("E-TEXTO", VERDE); dx.capa("E-LOSA", GRIS, "HIDDEN")


def _ejes(dx, blq, est, ox, oy, extra_n=0.0):
    """`extra_n` aleja los globos y cotas del lado norte (zapatas de la pérgola posterior en E-01)."""
    x0, y0, w, d = blq["x"] + ox, blq["y"] + oy, blq["w"], blq["d"]
    ex = est["ejes_x"]; ey = est["ejes_y"]
    if est["sistema"] == "mamposteria":
        ex = sorted(set(round(v, 1) for v in ex)); ey = sorted(set(round(v, 1) for v in ey))
    r = max(0.35, max(w, d) / 70)
    ext = r * 4
    for i, x in enumerate(ex):
        dx.linea((x0 + x, y0 - ext), (x0 + x, y0 + d + extra_n + ext), "E-EJES")
        dx.circulo((x0 + x, y0 + d + extra_n + ext + r), r, "E-EJES")
        dx.texto((x0 + x, y0 + d + extra_n + ext + r), str(i + 1), r, "E-TEXTO", centrado=True)
    for x1, x2 in zip(ex, ex[1:]):
        dx.cota((x0 + x1, y0 + d + extra_n + ext * 0.6), (x0 + x2, y0 + d + extra_n + ext * 0.6), 0.3)
    L = letras(len(ey))
    for j, y in enumerate(ey):
        dx.linea((x0 - ext, y0 + y), (x0 + w + ext, y0 + y), "E-EJES")
        dx.circulo((x0 - ext - r, y0 + y), r, "E-EJES")
        dx.texto((x0 - ext - r, y0 + y), L[j], r, "E-TEXTO", centrado=True)
    for y1, y2 in zip(ey, ey[1:]):
        dx.cota((x0 - ext * 0.6, y0 + y1), (x0 - ext * 0.6, y0 + y2), -0.3)


def _muros_cortante(dx, est, ox, oy, th):
    """Muros de concreto del núcleo, continuos desde la cimentación (antes sólo aparecían en la tabla)."""
    for eje, c, a, b, e in est.get("muros_cortante", ()):
        if eje == "h":
            dx.rect(a + ox, c - e / 2 + oy, b - a, e, "E-MUROS")
        else:
            dx.rect(c - e / 2 + ox, a + oy, e, b - a, "E-MUROS")
        px, py = ((a + b) / 2, c + (0.55 if eje == "h" else 0)) if eje == "h" else (c - 0.8, (a + b) / 2)
        dx.texto((px + ox, py + oy), "MC-1", th * 0.6, "E-TEXTO", centrado=True)


def cimentacion(dx, blq, est, ox, oy):
    _ejes(dx, blq, est, ox, oy, 2.6 if blq.get("pergola") else 0.0)
    th = max(0.2, max(blq["w"], blq["d"]) / 90)
    if est["sistema"] == "mamposteria":
        B = est["zap_corrida"]
        for a, b in est["muros"]:
            if abs(a[1] - b[1]) < 1e-6:
                dx.rect(min(a[0], b[0]) + ox - B / 2, a[1] + oy - B / 2, abs(b[0] - a[0]) + B, B, "E-ZAPATAS")
            else:
                dx.rect(a[0] + ox - B / 2, min(a[1], b[1]) + oy - B / 2, B, abs(b[1] - a[1]) + B, "E-ZAPATAS")
            dx.linea((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), "E-MUROS")
        for p in est["castillos"]:
            dx.rect(p[0] + ox - 0.075, p[1] + oy - 0.1, 0.15, 0.2, "E-CASTILLOS")
        dx.texto((blq["x"] + ox, blq["y"] + oy - 2.5), f"ZC-1: ZAPATA CORRIDA B = {B:.2f} m CON CONTRATRABE CT-1 20x40",
                 th, "E-TEXTO")
        return
    if est.get("losa_cim"):
        dx.rect(blq["x"] + ox - 0.5, blq["y"] + oy - 0.5, blq["w"] + 1, blq["d"] + 1, "E-ZAPATAS")
        for a, b in est["trabes"]:
            dx.linea((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), "E-TRABES")
        dx.texto((blq["x"] + ox, blq["y"] + oy - 3), "LOSA DE CIMENTACIÓN CON CONTRATRABES (VER TABLA)", th, "E-TEXTO")
    for x, y, B in est["zapatas"]:
        dx.rect(x + ox - B / 2, y + oy - B / 2, B, B, "E-ZAPATAS")
    for x, y, b, h in est["columnas"]:
        dx.rect(x + ox - b / 2, y + oy - h / 2, b, h, "E-COLUMNAS")
    _muros_cortante(dx, est, ox, oy, th)
    PO = blq.get("porche")
    if PO:
        for xx in PO["postes"]:
            dx.rect(xx + 0.1 - 0.3 + ox, blq["y"] - PO["fondo"] + 0.1 - 0.3 + oy, 0.6, 0.6, "E-ZAPATAS")
            dx.rect(xx + ox, blq["y"] - PO["fondo"] + oy, 0.2, 0.2, "E-COLUMNAS")
        dx.texto((PO["x0"] + ox, blq["y"] - PO["fondo"] - 0.9 + oy), "ZA-P: ZAPATA AISLADA 60x60 CM BAJO POSTE DE PORCHE 20x20 CM",
                 th * 0.6, "E-TEXTO")
    PG = blq.get("pergola")
    if PG:
        # postes de la pérgola posterior con zapata aislada, fuera de la losa de cimentación (antes faltaban en E-01)
        for xx in PG["postes"]:
            cx, cy = xx + PG["poste"] / 2 + ox, PG["y_poste"] + PG["poste"] / 2 + oy
            dx.rect(cx - 0.3, cy - 0.3, 0.6, 0.6, "E-ZAPATAS")
            dx.rect(cx - 0.1, cy - 0.1, 0.2, 0.2, "E-COLUMNAS")
        dx.texto((blq["x"] + 0.8 + ox, PG["y_poste"] - 0.75 + oy), "ZA-P: ZAPATA AISLADA 60x60 CM BAJO POSTE DE PÉRGOLA 20x20 CM",
                 th * 0.6, "E-TEXTO")
    P = blq.get("pilotis")
    if P:
        # columnas de la marquesina con zapata aislada, separada de la losa de cimentación del edificio (antes E-01 de
        # edificios no las incluía aunque AP-02 y AP-03 las dibujan)
        r_, yc = P["diam"] / 2, blq["y"] - P["fondo"] + P["diam"] / 2 + 0.05
        for cx in P["cols"]:
            dx.rect(cx - 0.4 + ox, yc - 0.4 + oy, 0.8, 0.8, "E-ZAPATAS")
            dx.circulo((cx + ox, yc + oy), r_, "E-COLUMNAS")
        dx.texto((blq["x"] + ox, yc - 0.8 + oy),
                 f"ZA-P: ZAPATA AISLADA 80x80 CM BAJO COLUMNA Ø{P['diam'] * 100:.0f} CM DE MARQUESINA e = {P['losa'] * 100:.0f} CM", th * 0.8, "E-TEXTO")
    if est["zapatas"]:
        B = est["zapatas"][0][2]
        dx.texto((blq["x"] + ox, blq["y"] + oy - 3), f"Z-1: ZAPATA AISLADA {B:.2f} x {B:.2f} m", th, "E-TEXTO")


def planta_est(dx, blq, est, cuartos, ox, oy):
    _ejes(dx, blq, est, ox, oy)
    th = max(0.2, max(blq["w"], blq["d"]) / 90)
    if est["sistema"] == "mamposteria":
        for a, b in est["muros"]:
            dx.linea((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), "E-MUROS")
        for p in est["castillos"]:
            dx.rect(p[0] + ox - 0.075, p[1] + oy - 0.1, 0.15, 0.2, "E-CASTILLOS")
        for c in cuartos:
            if not c["contenedor"]:
                dx.texto((c["x"] + ox + c["w"] / 2, c["y"] + oy + c["d"] / 2), f"L-1 h={est['calc']['h_losa_cm']}",
                         min(0.25, c["w"] / 10), "E-TEXTO", centrado=True)
                dx.linea((c["x"] + ox + 0.3, c["y"] + oy + 0.3), (c["x"] + ox + c["w"] - 0.3, c["y"] + oy + c["d"] - 0.3), "E-LOSA")
        dx.texto((blq["x"] + ox, blq["y"] + oy - 2.5), "MUROS DE BLOCK 15 cm, CASTILLOS K-1 15x20, DALAS D-1 15x20", th, "E-TEXTO")
        return
    for x, y, b, h in est["columnas"]:
        dx.rect(x + ox - b / 2, y + oy - h / 2, b, h, "E-COLUMNAS")
    if est["sistema"] == "acero":
        for a, b in est["trabes"]:
            dx.linea((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), "E-TRABES")
        y0, d = blq["y"] + oy, blq["d"]
        n = int(d / 1.5)
        x0, w = blq["x"] + ox, blq["w"]
        for k in range(n + 1):
            dx.linea((x0, y0 + k * 1.5), (x0 + w, y0 + k * 1.5), "E-LOSA")
        ey = est["ejes_y"]
        for ya, yb in ((ey[0], ey[1]), (ey[-2], ey[-1])):
            dx.linea((x0, y0 + ya), (x0 + w, y0 + yb), "E-TRABES")
            dx.linea((x0, y0 + yb), (x0 + w, y0 + ya), "E-TRABES")
        dx.texto((x0, y0 - 3), "MR-1: MARCO RÍGIDO / ARMADURA (VER TABLA) — LARGUEROS MONTEN 8\" @ 1.50 m — CONTRAVENTEO EN CRUZ",
                 th, "E-TEXTO")
        return
    for a, b in est["trabes"]:
        dx.linea((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), "E-TRABES")
    VO = blq.get("volado")
    if VO:
        # losa en volado de azotea con ménsulas en los ejes de columnas (antes E-02 de edificios no la mostraba)
        dx.rect(VO["x0"] + ox, blq["y"] - VO["fondo"] + oy, VO["x1"] - VO["x0"], VO["fondo"], "E-LOSA")
        for e in est["ejes_x"]:
            if blq["x"] + e < VO["x1"]:
                dx.linea((blq["x"] + e + ox, blq["y"] + oy), (blq["x"] + e + ox, blq["y"] - VO["fondo"] + oy), "E-TRABES")
        dx.texto((blq["x"] + ox + 0.4, blq["y"] - VO["fondo"] / 2 + oy),
                 f"LV-1 (SÓLO AZOTEA): VOLADO {VO['fondo']:.2f} m", th * 0.7, "E-TEXTO")
    for hx, hy, hw, hd, _ in est.get("huecos", ()):
        # cubos de escalera y elevadores: hueco en la losa (antes E-02 rotulaba losa L-1 sobre ellos)
        dx.rect(hx + ox, hy + oy, hw, hd, "E-LOSA")
        dx.linea((hx + ox, hy + oy), (hx + hw + ox, hy + hd + oy), "E-LOSA")
        dx.linea((hx + ox, hy + hd + oy), (hx + hw + ox, hy + oy), "E-LOSA")
        dx.texto((hx + hw / 2 + ox, hy + hd / 2 + oy), "HUECO", th * 0.7, "E-TEXTO", centrado=True)
    _muros_cortante(dx, est, ox, oy, th)
    c = est["calc"]
    ex, ey = est["ejes_x"], est["ejes_y"]
    for i in range(len(ex) - 1):
        for j in range(len(ey) - 1):
            cx = blq["x"] + ox + (ex[i] + ex[i + 1]) / 2
            cy = blq["y"] + oy + (ey[j] + ey[j + 1]) / 2
            if any(hx < cx - ox < hx + hw and hy < cy - oy < hy + hd for hx, hy, hw, hd, _ in est.get("huecos", ())):
                cy = blq["y"] + oy + ey[j] + 0.9                     # la losa queda en el pasillo, no en el cubo
            dx.texto((cx, cy), f"L-1 h={c['losa_cm']}", th * 0.8, "E-TEXTO", centrado=True)
    dx.texto((blq["x"] + ox, blq["y"] + oy - 3),
             f"C-1 {c['columna_cm']}x{c['columna_cm']}   T-1 {c['trabe_cm']}   f'c={c['fc']} kg/cm2   fy=4200 kg/cm2", th, "E-TEXTO")
