import random

def simulate_dice_rolls(num_rolls=100000):
    counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        dice_sum = random.randint(1, 6) + random.randint(1, 6)
        counts[dice_sum] += 1

    print(f"{'Sum':<5} | {'Monte Carlo (%)':<17} | {'Analytical (%)':<15}")
    print("-" * 43)

    analytical_probs = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 7: 16.67,
        8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }

    for s in range(2, 13):
        mc_prob = (counts[s] / num_rolls) * 100
        print(f"{s:<5} | {mc_prob:<17.2f} | {analytical_probs[s]:<15.2f}")

if __name__ == "__main__":
    simulate_dice_rolls()
