#!/usr/bin/env python3
"""
Compute US federal personal income tax for 2009 rates based on filing status and taxable income.
Prompts the user to enter:
 - filing status: 0=single, 1=married filing jointly/qualifying widow(er), 2=married filing separately, 3=head of household
 - taxable income (float)

Outputs the computed tax formatted to two decimal places.
"""

from typing import List, Tuple

# A bracket is (upper_bound, rate). Use None for no upper bound (infinite).
Brackets = List[Tuple[float, float]]

TAX_BRACKETS = {
    0: [  # Single
        (8350.0, 0.10),
        (33950.0, 0.15),
        (82250.0, 0.25),
        (171550.0, 0.28),
        (372950.0, 0.33),
        (float("inf"), 0.35),
    ],
    1: [  # Married filing jointly or qualifying widow(er)
        (16700.0, 0.10),
        (67900.0, 0.15),
        (137050.0, 0.25),
        (208850.0, 0.28),
        (372950.0, 0.33),
        (float("inf"), 0.35),
    ],
    2: [  # Married filing separately
        (8350.0, 0.10),
        (33950.0, 0.15),
        (68525.0, 0.25),   # note: 68,525 = half of 137,050
        (104425.0, 0.28),
        (186475.0, 0.33),
        (float("inf"), 0.35),
    ],
    3: [  # Head of household
        (11950.0, 0.10),
        (45500.0, 0.15),
        (117450.0, 0.25),
        (190200.0, 0.28),
        (372950.0, 0.33),
        (float("inf"), 0.35),
    ],
}


def compute_tax(income: float, brackets: Brackets) -> float:
    """
    Compute tax for a given income and a list of brackets.
    Each bracket is (upper_bound, rate).
    """
    tax = 0.0
    lower = 0.0
    remaining = income

    for upper, rate in brackets:
        if income <= lower:
            break
        taxable_in_this_bracket = min(income, upper) - lower
        if taxable_in_this_bracket > 0:
            tax += taxable_in_this_bracket * rate
        lower = upper

    return tax


def prompt_and_compute():
    print("Enter filing status (0=single, 1=married filing jointly/qualifying widow(er),")
    print("                     2=married filing separately, 3=head of household)")
    try:
        status_input = input("Filing status (0/1/2/3): ").strip()
        status = int(status_input)
    except ValueError:
        print("Invalid filing status. Please enter an integer 0, 1, 2, or 3.")
        return

    if status not in TAX_BRACKETS:
        print("Invalid filing status. Please enter 0, 1, 2, or 3.")
        return

    try:
        income_input = input("Taxable income (e.g. 50000.00): ").strip()
        income = float(income_input)
        if income < 0:
            print("Taxable income cannot be negative.")
            return
    except ValueError:
        print("Invalid income. Please enter a numeric value.")
        return

    brackets = TAX_BRACKETS[status]
    tax = compute_tax(income, brackets)
    print(f"Computed tax: ${tax:,.2f}")


if __name__ == "__main__":
    # Example: for quick testing you can uncomment the lines below:
    # print("Example: single with $10000 taxable income -> $1082.50")
    # print(compute_tax(10000.0, TAX_BRACKETS[0]))
    prompt_and_compute()