import numpy as np
import matplotlib.pyplot as plt

def simulate(n: int = 200_000):
    rolls1 = np.random.randint(1,7,size=n)
    rolls2 = np.random.randint(1,7,size=n)
    sums = rolls1 + rolls2
    counts = {s:int((sums==s).sum()) for s in range(2,13)}
    probs  = {s: c/n for s,c in counts.items()}
    return counts, probs

def theoretical():
    favorable = {2:1,3:2,4:3,5:4,6:5,7:6,8:5,9:4,10:3,11:2,12:1}
    return {s: c/36 for s,c in favorable.items()}

if __name__ == "__main__":
    np.random.seed(42)
    counts, p_est = simulate(300_000)
    p_theor = theoretical()

    xs = list(range(2,13))
    plt.figure(figsize=(9,5))
    plt.bar([x-0.2 for x in xs],[p_est[x] for x in xs], width=0.4, label="Monte Carlo")
    plt.bar([x+0.2 for x in xs],[p_theor[x] for x in xs], width=0.4, label="Теорія")
    plt.xticks(xs); plt.ylabel("Ймовірність"); plt.legend(); plt.title("Суми двох кубиків")
    plt.show()

    # короткий друк
    for s in xs:
        print(f"{s:>2}: MC={p_est[s]:.4f} | Теор={p_theor[s]:.4f} | Δ={abs(p_est[s]-p_theor[s]):.4f}")