
"""
Task 3: Payment Run with Exact Decimals
"""

import csv
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict


# Project title and payment rate
TITLE = "Task 3: Payment Run with Exact Decimals"
PRICE_PER_KG = Decimal("24.50")
TWO_PLACES = Decimal("0.01")


# Calculate payment using Decimal
def calculate_payment(kilograms):
    kilograms = Decimal(str(kilograms))

    payment = kilograms * PRICE_PER_KG

    return payment.quantize(
        TWO_PLACES,
        rounding=ROUND_HALF_UP
    )


# Three assertion tests
def run_tests():
    assert calculate_payment("10") == Decimal("245.00")
    assert calculate_payment("0") == Decimal("0.00")
    assert calculate_payment("1.25") == Decimal("30.63")

    print("All 3 tests passed successfully!")


# Automatically locate the input CSV file
def find_input_file():
    project_folder = Path(__file__).resolve().parent

    matches = list(
        project_folder.rglob("collections_2026-11-C2.csv")
    )

    if not matches:
        raise FileNotFoundError(
            "collections_2026-11-C2.csv was not found."
        )

    return matches[0]


# Process deliveries and calculate grower payments
def process_deliveries():

    grower_totals = defaultdict(
        lambda: Decimal("0.00")
    )

    input_file = find_input_file()

    total_records = 0

    # Read delivery records
    with open(
        input_file,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            grower = row["grower_code"]
            kilograms = Decimal(row["kg"])

            grower_totals[grower] += kilograms
            total_records += 1

    # Prepare output CSV
    output_file = (
        Path(__file__).resolve().parent
        / "grower_payments.csv"
    )

    total_kilograms = Decimal("0.00")
    total_payment = Decimal("0.00")

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "grower",
            "kilograms",
            "payment"
        ])

        # Calculate and save each grower's payment
        for grower in sorted(grower_totals):

            kilograms = grower_totals[grower]

            payment = calculate_payment(kilograms)

            writer.writerow([
                grower,
                f"{kilograms:.2f}",
                f"{payment:.2f}"
            ])

            total_kilograms += kilograms
            total_payment += payment

    # Print final report
    print("\n========== PAYMENT REPORT ==========")

    print("Total delivery records:", total_records)

    print("Number of growers:", len(grower_totals))

    print(
        "Total kilograms:",
        f"{total_kilograms:.2f}"
    )

    print(
        "Total payment for all growers: Rs.",
        f"{total_payment:.2f}"
    )

    print("\nCSV file created successfully!")
    print("Output file:", output_file.name)


# Main program
if __name__ == "__main__":

    print(TITLE)

    run_tests()

    process_deliveries()
