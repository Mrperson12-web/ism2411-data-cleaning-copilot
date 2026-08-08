# ISM 2411 Data Cleaning with Copilot

## Project Description

This project is a small Python data-cleaning pipeline created for ISM 2411. It takes a messy sales dataset and produces a cleaner CSV file that is easier to use for analysis.

The raw dataset contains inconsistent column names, extra whitespace, missing values, negative values, and malformed records. The Python script processes these issues without manually changing the original CSV.

GitHub Copilot was used to generate portions of the Python functions. The generated code was reviewed, tested, and modified to fit the dataset and assignment requirements.

## Cleaning Steps

The script performs the following steps:

1. Loads the raw sales data.
2. Standardizes column names by removing whitespace and converting names to lowercase.
3. Removes leading and trailing whitespace from product names and categories.
4. Converts price and quantity fields to numeric values.
5. Removes rows with missing prices or quantities.
6. Removes rows with negative prices or quantities.
7. Saves the cleaned dataset as `sales_data_clean.csv`.

Zero quantities are retained because the assignment specifically requires removing negative quantities, and zero is not a negative value.

## Project Structure

```text
ism2411-data-cleaning-copilot/
├── data/
│   ├── raw/
│   │   └── sales_data_raw.csv
│   └── processed/
│       └── sales_data_clean.csv
├── src/
│   └── data_cleaning.py
├── README.md
└── reflection.md
```

## How to Run

Make sure Python and pandas are installed.

From the project root directory, run:

```bash
python3 src/data_cleaning.py
```

The cleaned file will be created at:

```text
data/processed/sales_data_clean.csv
```

The script also prints the first few cleaned rows to the terminal.

## Technologies

* Python
* pandas
* Git
* GitHub
* GitHub Copilot
