import math
import matplotlib.pyplot as plt

def draw_square(ax, x, y, size, angle, **kw):
    # квадрат з центру нижнього ребра (x,y), кут у радіанах
    c, s = math.cos(angle), math.sin(angle)
    # 4 вершини
    p0 = (x, y)
    p1 = (x + size*c, y + size*s)
    p2 = (p1[0] - size*s, p1[1] + size*c)
    p3 = (x - size*s, y + size*c)
    ax.plot([p0[0], p1[0], p2[0], p3[0], p0[0]],
            [p0[1], p1[1], p2[1], p3[1], p0[1]], **kw)
    return p3, p2  # верхні лівий/правий кути

def pythagoras_tree(ax, x, y, size, angle, depth, color="#7A1F1F"):
    if depth == 0:
        return
    pL, pR = draw_square(ax, x, y, size, angle, color=color)
    # катети для наступних квадратів (теорема Піфагора для рівнобедр. прям.кут. трикутника)
    new_size = size / math.sqrt(2)
    # ліве «плече»
    pythagoras_tree(ax, pL[0], pL[1], new_size, angle + math.pi/4, depth-1, color=color)
    # праве «плече»
    pythagoras_tree(ax, pR[0], pR[1], new_size, angle - math.pi/4, depth-1, color=color)

if __name__ == "__main__":
    depth = 8  # змінюй рівень рекурсії
    fig, ax = plt.subplots(figsize=(8,8))
    pythagoras_tree(ax, x=0, y=0, size=1.0, angle=math.pi/2, depth=depth)
    ax.set_aspect("equal"); ax.axis("off")
    plt.show()