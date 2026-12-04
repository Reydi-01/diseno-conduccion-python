"""Esquema del caso: conducción a presión de A a B y punto de operación de la bomba."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

# Valores ilustrativos (esquema sin escala)
L, zA, zB, pB, hperd = 2000.0, 100.0, 130.0, 15.0, 20.0
H = (zB - zA) + hperd + pB
TUBO, PIEZ, COTA = "#1f5fa8", "#c0392b", "#555555"

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(17, 7.5), gridspec_kw={"width_ratios": [2.3, 1]})

# (a) Perfil de la conducción
x = np.array([0.0, L])
terreno = np.array([zA, zB])
ax.fill_between([-250, 0, L, L + 300], [zA - 25] * 4, [zA, zA, zB, zB], color="#e9dcc3", zorder=0)
ax.plot([-250, 0, L, L + 300], [zA, zA, zB, zB], color="#8a6d3b", lw=1.5, label="Terreno")
ax.plot(x, terreno - 1.2, color=TUBO, lw=5, solid_capstyle="butt", label="Tubería (material, DN, clase)")

# Fuente de abastecimiento y bomba en A
ax.add_patch(Rectangle((-290, zA - 22), 210, 19, fc="#cfe3f7", ec="black"))
ax.text(-205, zA - 12.5, "Fuente\n(cárcamo,\npozo o tanque)", ha="center", va="center", fontsize=8)
ax.plot([-88, -88, 0], [zA - 17, zA - 1.2, zA - 1.2], color=TUBO, lw=3)
ax.plot(-45, zA - 1.2, marker="o", ms=20, mfc="white", mec="black", mew=1.5, zorder=3)
ax.plot(-43, zA - 1.2, marker=">", ms=9, color="black", zorder=4)
ax.text(-45, zA + 4, "Bomba", ha="center", fontsize=9, fontweight="bold")


def valvula(xv, etiqueta, dy=6, rot=90):
    yv = zA + (zB - zA) * xv / L - 1.2
    ax.plot([xv, xv], [yv, yv + dy], color="black", lw=1.5)
    ax.plot(xv, yv + dy, marker="s", ms=7, color="black")
    arriba = dy > 0
    ax.text(xv, yv + dy + (2 if arriba else -2), etiqueta, ha="center", va="bottom" if arriba else "top",
            fontsize=8.5, rotation=rot)


# Accesorios mínimos
for xv, et in [(60, "Válvula check"), (130, "Válvula de\ncompuerta"), (200, "Válvula de alivio")]:
    valvula(xv, et)
valvula(300, "Desagüe\n(punto bajo)", dy=-7, rot=0)
valvula(1150, "Válvula de aire", dy=6)
valvula(L - 150, "Válvula de aire\n(punto alto)", dy=6, rot=0)

# Punto B
ax.add_patch(Rectangle((L, zB - 1.2), 150, 9, fc="#cfe3f7", ec="black"))
ax.text(L + 75, zB + 3.3, "Entrega", ha="center", va="center", fontsize=8)

# Línea piezométrica
ax.plot([0, L], [zA + H, zB + pB], ls="--", color=PIEZ, lw=2, label="Línea piezométrica")


def cota(x0, y0, y1, texto, lado=1, color=COTA):
    ax.annotate("", xy=(x0, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", color=color, lw=1.3))
    ax.text(x0 + lado * 25, (y0 + y1) / 2, texto, ha="left" if lado > 0 else "right", va="center",
            fontsize=9.5, color=color)


ax.plot([-60, L + 220], [zA + H, zA + H], color=COTA, lw=0.8, ls=":")
ax.plot([L, L + 220], [zB + pB, zB + pB], color=COTA, lw=0.8, ls=":")
ax.plot([L, L + 440], [zA, zA], color=COTA, lw=0.8, ls=":")
ax.plot([L + 150, L + 440], [zB, zB], color=COTA, lw=0.8, ls=":")
cota(-60, zA, zA + H, "H = CDT\n(carga que debe\ndar la bomba)", color=PIEZ)
cota(L + 180, zB + pB, zA + H, "hf + hm\n(fricción y\naccesorios)")
cota(L + 180, zB, zB + pB, "pB/γ (presión\nrequerida en B)")
cota(L + 400, zA, zB, "Δz = zB − zA")
ax.annotate("", xy=(L, zA - 18), xytext=(0, zA - 18), arrowprops=dict(arrowstyle="<->", color=COTA))
ax.text(L / 2, zA - 16.5, "L (longitud de la conducción)", ha="center", va="bottom", fontsize=9.5, color=COTA)
ax.text(60, zA - 4.5, "A (zA)", ha="center", va="top", fontsize=11, fontweight="bold")
ax.text(L, zB - 4.5, "B (zB)", ha="center", va="top", fontsize=11, fontweight="bold")

ax.text(L * 0.34, zA + H + 7,
        "H = (zB − zA) + hf + hm + pB/γ          P = γ·Q·H / η",
        ha="center", fontsize=11, bbox=dict(fc="white", ec=PIEZ))
ax.set_xlim(-300, L + 680)
ax.set_ylim(zA - 26, zA + H + 14)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel("Distancia (esquema sin escala)")
ax.set_ylabel("Cota")
ax.legend(loc="center left", bbox_to_anchor=(0.22, 0.50), fontsize=9, frameon=False)
ax.set_title("(a) Conducción de A a B con el juego mínimo de accesorios", fontsize=12, loc="left")

# (b) Caso con bomba existente
Q = np.linspace(0, 60, 200)
Hb = 95 - 0.012 * Q**2
H0 = (zB - zA) + pB
sistemas = [(0.034, "DN menor: no entrega Q", "#999999"), (0.0060, "DN mayor: cumple", TUBO)]
Qd = 40
ax2.plot(Q, Hb, color="black", lw=2.2, label="Curva de la bomba (np.polyfit)")
for k, et, c in sistemas:
    ax2.plot(Q, H0 + k * Q**2, color=c, lw=2, label=f"Curva del sistema, {et}")
    qop = np.sqrt((95 - H0) / (0.012 + k))
    ax2.plot(qop, 95 - 0.012 * qop**2, "o", color=c, ms=8, zorder=5)
ax2.axvline(Qd, color=PIEZ, ls="--", lw=1.5)
ax2.text(Qd + 0.8, 8, "Q de diseño", color=PIEZ, fontsize=9.5, rotation=90, va="bottom")
ax2.axhline(H0, color=COTA, ls=":", lw=1)
ax2.text(1, H0 + 1.5, "Δz + pB/γ", color=COTA, fontsize=9)
ax2.text(1.5, 62, "Punto de operación:\nbomba = sistema\nSe acepta si Qop ≥ Q", fontsize=9.5,
         va="bottom", bbox=dict(fc="white", ec="black"))
ax2.set_xlim(0, 60)
ax2.set_ylim(0, 105)
ax2.set_xlabel("Gasto Q (L/s)")
ax2.set_ylabel("Carga H (m)")
ax2.set_xticks([])
ax2.set_yticks([])
ax2.legend(loc="lower left", fontsize=8.5, frameon=False)
ax2.set_title("(b) Caso con bomba existente", fontsize=12, loc="left")

fig.tight_layout()
out = Path(__file__).with_name("esquema_caso")
fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
fig.savefig(out.with_suffix(".svg"), bbox_inches="tight")
