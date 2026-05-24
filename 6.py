items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

# Greedy
def greedy_algorithm(items, budget):
    # Sort items by calorie-to-cost ratio descending
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    chosen = []
    total_calories = 0

    for item, data in sorted_items:
        if budget >= data['cost']:
            budget -= data['cost']
            total_calories += data['calories']
            chosen.append(item)

    return chosen, total_calories

# DP
def dynamic_programming(items, budget):
    names = list(items.keys())
    dp = [[0] * (budget + 1) for _ in range(len(names) + 1)]

    for i in range(1, len(names) + 1):
        cost = items[names[i-1]]['cost']
        cal = items[names[i-1]]['calories']
        for w in range(1, budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-cost] + cal)
            else:
                dp[i][w] = dp[i-1][w]

    # Backtrack to find chosen items
    chosen, w = [], budget
    for i in range(len(names), 0, -1):
        if dp[i][w] != dp[i-1][w]:
            chosen.append(names[i-1])
            w -= items[names[i-1]]['cost']

    return chosen, dp[-1][-1]

if __name__ == "__main__":
    test_budget = 100

    greedy_items, greedy_cal = greedy_algorithm(items, test_budget)
    print(f"Greedy -> Items: {greedy_items}, Calories: {greedy_cal}")

    dp_items, dp_cal = dynamic_programming(items, test_budget)
    print(f"DP     -> Items: {dp_items}, Calories: {dp_cal}")
