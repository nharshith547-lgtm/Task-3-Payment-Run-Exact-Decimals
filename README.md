# Task 3: Payment Run with Exact Decimals

## Project Overview

This project calculates payments for tea growers based on their delivered kilograms using Python. It uses the Decimal module to ensure accurate financial calculations and avoid floating-point precision errors.

## Features

- Reads delivery records from a CSV file.
- Groups deliveries using grower codes.
- Calculates total kilograms for each grower.
- Calculates payments at ₹24.50 per kilogram.
- Uses Python Decimal for accurate calculations.
- Applies ROUND_HALF_UP to round payments to two decimal places.
- Includes three assertion tests.
- Generates a grower-wise payment report in CSV format.

## Technologies Used

- Python
- CSV module
- Decimal module
- Pathlib
- Collections

## Project Files

- `task3_payment.py` – Main Python program containing payment calculations and tests.
- `collections_2026-11-C2.csv` – Input delivery records.
- `grower_payments.csv` – Generated grower-wise payment report.
- `PROJECT-EXPLANATION.md` – Explanation of the project.

## How to Run

Make sure Python is installed.

Run the following command from the project folder:

```bash
python task3_payment.py
```

## Testing

The program includes three assertion tests to verify payment calculations for different kilogram values.

## Output

The program displays the number of delivery records, number of growers, total kilograms and total payment. It also generates `grower_payments.csv` containing the individual grower payments.

## Conclusion

The project demonstrates accurate financial calculations using Python Decimal and automated CSV processing for grower payments.