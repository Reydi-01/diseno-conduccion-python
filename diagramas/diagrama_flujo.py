"""Diagrama de flujo del algoritmo de selección de la tubería."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

AZUL, VERDE, ROJO, GRIS, AMBAR = "#dbe8f6", "#dcefdc", "#f8dcdc", "#ececec", "#fbedc9"
fig, ax = plt.subplots(figsize=(17, 11))
ax.set_xlim(0, 17)
ax.set_ylim(0, 11)
ax.axis("off")


def caja(x, y, txt, w=3.2, h=0.7, color=AZUL, forma="proceso"):
    """Dibuja un bloque centrado en (x, y) y regresa sus medidas."""
    if forma == "decision":
        pts = [(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)]
        ax.add_patch(Polygon(pts, closed=True, fc=AMBAR, ec="black", lw=1))
    elif forma == "datos":
        d = 0.2
        pts = [(x - w / 2 + d, y + h / 2), (x + w / 2 + d, y + h / 2),
               (x + w / 2 - d, y - h / 2), (x - w / 2 - d, y - h / 2)]
        ax.add_patch(Polygon(pts, closed=True, fc=color, ec="black", lw=1))
    else:
        estilo = "round,pad=0.02,rounding_size=0.24" if forma == "terminal" else "round,pad=0.02,rounding_size=0.06"
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=estilo, fc=color, ec="black", lw=1))
    ax.text(x, y, txt, ha="center", va="center", fontsize=9, wrap=True)
    return {"x": x, "y": y, "w": w, "h": h}


def flecha(p1, p2, txt="", quiebre=None, pos_txt=0.5, dx_txt=0.12, dy_txt=0.0):
    """Flecha de p1 a p2; quiebre es una lista de puntos intermedios."""
    pts = [p1] + (quiebre or []) + [p2]
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=1)
    ax.annotate("", xy=pts[-1], xytext=pts[-2], arrowprops=dict(arrowstyle="-|>", color="black", lw=1))
    if txt:
        a, b = pts[0], pts[1]
        ax.text(a[0] + (b[0] - a[0]) * pos_txt + dx_txt, a[1] + (b[1] - a[1]) * pos_txt + dy_txt,
                txt, fontsize=8.5, fontweight="bold", ha="left", va="center")


def abajo(c):
    return (c["x"], c["y"] - c["h"] / 2)


def arriba(c):
    return (c["x"], c["y"] + c["h"] / 2)


def der(c):
    return (c["x"] + c["w"] / 2, c["y"])


def izq(c):
    return (c["x"] - c["w"] / 2, c["y"])


# Títulos de columna
for x, t in [(3.0, "1. Preparación"), (7.6, "2. Evaluación de cada tubería"), (14.3, "3. Selección y resultados")]:
    ax.text(x, 10.7, t, ha="center", fontsize=12, fontweight="bold")

# Columna 1: preparación
c1 = 3.0
ini = caja(c1, 10.0, "Inicio", w=1.8, h=0.5, color=GRIS, forma="terminal")
leer = caja(c1, 9.1, "Leer los CSV de datos/ con pandas\n(tuberías, materiales, accesorios,\ncriterios, parámetros)", h=0.85)
ent = caja(c1, 7.85, "Datos del usuario (widgets):\nescenario, caso con o sin bomba,\nQ, zA, zB, L, pB, T, método;\ncurva de la bomba (si existe)",
           w=3.4, h=1.05, forma="datos")
val = caja(c1, 6.35, "¿Datos\nválidos?", w=2.2, h=1.0, forma="decision")
err = caja(0.75, 6.35, "Mensaje\nde error", w=1.2, h=0.7, color=ROJO)
prep = caja(c1, 4.75, "Preparar el cálculo:\nρ y ν a la temperatura T (np.interp)\nlímites de velocidad del escenario\nΣK del juego mínimo de accesorios\nfactor de temperatura de cada material",
            w=3.6, h=1.35)
flecha(abajo(ini), arriba(leer))
flecha(abajo(leer), arriba(ent))
flecha(abajo(ent), arriba(val))
flecha(izq(val), der(err), "No", pos_txt=0.2, dy_txt=0.15)
flecha(arriba(err), izq(ent), quiebre=[(0.75, 7.85)])
flecha(abajo(val), arriba(prep), "Sí", pos_txt=0.4)

# Columna 2: ciclo sobre el catálogo
c2 = 7.6
cic = caja(c2, 10.0, "Para cada tubería del catálogo\n(material, clase, DN)", w=3.4, h=0.7, color=VERDE)
temp = caja(c2, 8.95, "¿T ≤ T máx\ndel material?", w=2.6, h=0.95, forma="decision")
hid = caja(c2, 7.55, "Gasto de cálculo: sin bomba, Q;\ncon bomba, Qop (bomba = sistema)\nV = Q/A, Re, f (Colebrook), hf, hm\nH = (zB − zA) + hf + hm + pB",
           w=3.8, h=1.2)
vel = caja(c2, 6.0, "¿vmín ≤ V ≤ vmáx?\ncon bomba: ¿Qop ≥ Q?", w=3.4, h=1.1, forma="decision")
pre = caja(c2, 4.5, "¿pmáx ≤ Ptrab · fT?", w=3.2, h=1.0, forma="decision")
cos = caja(c2, 3.05, "Golpe de ariete ΔH = a·V/g (aviso)\nPotencia P = γQH/η\nCosto = tubería + válvulas + energía\nGuardar la opción que cumple", w=3.8, h=1.1, color=VERDE)
mas = caja(c2, 1.65, "¿Quedan\ntuberías?", w=2.2, h=0.95, forma="decision")
des = caja(11.0, 6.0, "Descartar y\nregistrar el motivo", w=2.0, h=0.8, color=ROJO)

flecha(der(prep), izq(cic), quiebre=[(5.1, 4.75), (5.1, 10.0)])
flecha(abajo(cic), arriba(temp))
flecha(abajo(temp), arriba(hid), "Sí", pos_txt=0.3)
flecha(abajo(hid), arriba(vel))
flecha(abajo(vel), arriba(pre), "Sí", pos_txt=0.3)
flecha(abajo(pre), arriba(cos), "Sí", pos_txt=0.3)
flecha(abajo(cos), arriba(mas))
flecha(der(temp), arriba(des), "No", quiebre=[(11.0, 8.95)], pos_txt=0.15, dy_txt=0.15)
flecha(der(vel), izq(des), "No", pos_txt=0.25, dy_txt=0.15)
flecha(der(pre), abajo(des), "No", quiebre=[(11.0, 4.5)], pos_txt=0.25, dy_txt=0.15)
flecha((11.0, 4.5), der(mas), quiebre=[(11.0, 1.65)])
flecha(izq(mas), izq(cic), "Sí", quiebre=[(5.5, 1.65), (5.5, 10.0)], pos_txt=0.5, dx_txt=-0.2, dy_txt=0.15)

# Columna 3: selección y resultados
c3 = 14.3
hay = caja(c3, 1.65, "¿Alguna\nopción cumple?", w=2.4, h=0.95, forma="decision")
nin = caja(c3, 3.05, "Informar que ninguna cumple\ny cuál criterio la descartó", w=3.0, h=0.75, color=ROJO)
ord_ = caja(c3, 9.85, "Ordenar las opciones con precio\npor costo total (inversión + energía)\n(menor costo = recomendación)", w=3.6, h=0.95, color=VERDE)
pot = caja(c3, 8.35, "Motor comercial inmediato\nsuperior a la potencia de\nla opción recomendada", w=3.4, h=0.95)
res = caja(c3, 6.7, "Resultados:\ntabla de opciones y descartes,\nperfil con línea piezométrica,\ncurvas bomba-sistema, costos",
           w=3.4, h=1.2, forma="datos")
fin = caja(c3, 5.3, "Fin", w=1.8, h=0.5, color=GRIS, forma="terminal")

flecha(abajo(mas), (c2, 0.6), "No", pos_txt=0.6)
ax.plot([c2, 12.3, 12.3], [0.6, 0.6, 1.65], color="black", lw=1)
flecha((12.3, 1.65), izq(hay))
flecha(arriba(hay), abajo(nin), "No", pos_txt=0.3)
flecha(der(hay), der(ord_), "Sí", quiebre=[(16.6, 1.65), (16.6, 9.85)], pos_txt=0.3, dy_txt=0.15)
flecha(abajo(ord_), arriba(pot))
flecha(abajo(pot), arriba(res))
flecha(abajo(res), arriba(fin))
flecha(izq(nin), izq(fin), quiebre=[(12.5, 3.05), (12.5, 5.3)])

out = Path(__file__).with_name("diagrama_flujo")
fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
fig.savefig(out.with_suffix(".svg"), bbox_inches="tight")
