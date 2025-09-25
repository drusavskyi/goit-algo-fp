from typing import Dict, Tuple, List

items: Dict[str, Dict[str, int]] = {
  "pizza": {"cost": 50, "calories": 300},
  "hamburger": {"cost": 40, "calories": 250},
  "hot-dog": {"cost": 30, "calories": 200},
  "pepsi": {"cost": 10, "calories": 100},
  "cola": {"cost": 15, "calories": 220},
  "potato": {"cost": 25, "calories": 350}
}

# 1) Жадібний за співвідношенням кал/вартість
def greedy_algorithm(budget: int) -> Tuple[int, List[str]]:
    ranked = sorted(items.items(), key=lambda kv: kv[1]["calories"]/kv[1]["cost"], reverse=True)
    total_cal = 0; chosen = []; money = budget
    for name, info in ranked:
        if info["cost"] <= money:
            chosen.append(name); money -= info["cost"]; total_cal += info["calories"]
    return total_cal, chosen

# 2) Динамічне програмування (0/1 рюкзак)
def dynamic_programming(budget: int) -> Tuple[int, List[str]]:
    names = list(items.keys())
    n = len(names)
    dp = [[0]*(budget+1) for _ in range(n+1)]
    for i in range(1,n+1):
        cost = items[names[i-1]]["cost"]
        cal  = items[names[i-1]]["calories"]
        for w in range(budget+1):
            dp[i][w] = dp[i-1][w]
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-cost] + cal)
    # Відновлення вибору
    w = budget; chosen=[]
    for i in range(n,0,-1):
        if dp[i][w] != dp[i-1][w]:
            chosen.append(names[i-1])
            w -= items[names[i-1]]["cost"]
    chosen.reverse()
    return dp[n][budget], chosen

if __name__ == "__main__":
    B = 100
    g_cal, g_set = greedy_algorithm(B)
    d_cal, d_set = dynamic_programming(B)
    print("Бюджет:", B)
    print("Greedy :", g_cal, g_set)
    print("DP     :", d_cal, d_set)