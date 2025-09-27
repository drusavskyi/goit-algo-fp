import math
import argparse
import matplotlib.pyplot as plt

def draw_square(ax, x, y, size, angle, color="#7A1F1F", lw=1.2):
    """
    Малює квадрат, опертий на відрізок нижньої сторони з центром у (x, y),
    орієнтований під кутом `angle` (у радіанах) до осі OX.
    Повертає координати верхніх лівого та правого кутів (для рекурсії).
    """
    c, s = math.cos(angle), math.sin(angle)

    p0 = (x, y)
    p1 = (x + size * c, y + size * s)
    p2 = (p1[0] - size * s, p1[1] + size * c)
    p3 = (x - size * s, y + size * c)

    ax.plot(
        [p0[0], p1[0], p2[0], p3[0], p0[0]],
        [p0[1], p1[1], p2[1], p3[1], p0[1]],
        color=color, lw=lw
    )
    # верхні кути: лівий (p3) і правий (p2)
    return p3, p2

def pythagoras_tree(ax, x, y, size, angle, depth,
                    color="#7A1F1F", lw=1.2, theta=math.pi/4, root=True):
    """
    Рекурсивно малює дерево Піфагора.
    За замовчуванням theta = pi/4 (45°) — симетричне дерево, як у прикладі.
    """
    if depth == 0:
        return

    # Додатково малюємо «стовбур» під кореневим квадратом,
    # щоб було схоже на приклад із завдання.
    if root:
        ax.plot([x, x], [y - size, y], color=color, lw=lw)

    # Малюємо квадрат та беремо верхні кути для «плечей»
    pL, pR = draw_square(ax, x, y, size, angle, color=color, lw=lw)

    # Для симетричного дерева (45°) обидва наступні квадрати мають однаковий масштаб:
    # new_size = size / sqrt(2). Якщо захочеш довільний кут, можна розкоментувати
    # і використовувати: left_size=size*math.cos(theta), right_size=size*math.sin(theta)
    new_size = size / math.sqrt(2)

    # Ліва гілка
    pythagoras_tree(ax, pL[0], pL[1], new_size, angle + theta,
                    depth - 1, color=color, lw=lw, theta=theta, root=False)
    # Права гілка
    pythagoras_tree(ax, pR[0], pR[1], new_size, angle - theta,
                    depth - 1, color=color, lw=lw, theta=theta, root=False)

def parse_args():
    ap = argparse.ArgumentParser(description="Піфагорове дерево (фрактал)")
    ap.add_argument("-d", "--depth", type=int, default=None,
                    help="рівень рекурсії (напр. 10)")
    ap.add_argument("--size", type=float, default=1.0,
                    help="розмір базового квадрата (за замовч. 1.0)")
    ap.add_argument("--theta", type=float, default=45.0,
                    help="кут відхилення гілок у градусах (за замовч. 45)")
    ap.add_argument("--color", default="#7A1F1F",
                    help="колір ліній (hex або назва matplotlib)")
    ap.add_argument("--linewidth", "-w", type=float, default=1.2,
                    help="товщина ліній")
    ap.add_argument("--figsize", type=float, nargs=2, default=(8, 8),
                    help="розмір фігури, напр. --figsize 8 8")
    return ap.parse_args()

if __name__ == "__main__":
    args = parse_args()

    # якщо користувач не передав глибину – запитуємо інтерактивно
    if args.depth is None:
        try:
            entered = input("Введіть рівень рекурсії (напр. 10, Enter щоб лишити 10): ").strip()
            depth = int(entered) if entered else 10
        except ValueError:
            depth = 10
    else:
        depth = args.depth

    theta_rad = math.radians(args.theta)

    fig, ax = plt.subplots(figsize=tuple(args.figsize))
    # стартова орієнтація вгору (π/2), база в (0,0)
    pythagoras_tree(ax, x=0.0, y=0.0, size=args.size,
                    angle=math.pi/2, depth=depth,
                    color=args.color, lw=args.linewidth, theta=theta_rad, root=True)

    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout()
    plt.show()