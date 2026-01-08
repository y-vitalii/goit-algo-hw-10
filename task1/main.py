from pulp import (
    LpMaximize,
    LpProblem,
    LpVariable,
    LpStatus,
    value,
    PULP_CBC_CMD,
)


def main():
    WATER = 100
    SUGAR = 50
    LEMON_JUICE = 30
    FRUIT_PUREE = 40

    model = LpProblem("Production_Optimization", LpMaximize)

    lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
    fruit_juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    model += lemonade + fruit_juice, "Total_Produced"

    model += 2 * lemonade + 1 * fruit_juice <= WATER, "Water_limit"
    model += lemonade <= SUGAR, "Sugar_limit"
    model += lemonade <= LEMON_JUICE, "Lemon_juice_limit"
    model += 2 * fruit_juice <= FRUIT_PUREE, "Fruit_puree_limit"

    model.solve(PULP_CBC_CMD(msg=False))

    print("Status:", LpStatus[model.status])

    L = int(value(lemonade))
    J = int(value(fruit_juice))

    print("Lemonade:", L)
    print("Fruit Juice:", J)
    print("Total Produced:", L + J)

    print("\nResources usage:")
    print(f"Water: {2*L + J}/{WATER}")
    print(f"Sugar: {L}/{SUGAR}")
    print(f"Lemon juice: {L}/{LEMON_JUICE}")
    print(f"Fruit puree: {2*J}/{FRUIT_PUREE}")


if __name__ == "__main__":
    main()
