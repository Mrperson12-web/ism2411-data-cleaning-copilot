# Reflection

For this project, I used GitHub Copilot to help generate portions of my Python data-cleaning code. I used Copilot for the `load_data()` and `clean_column_names()` functions. I reviewed the code and tested it against the provided sales dataset instead of accepting the generated code without checking it.

One important modification I made was to the `load_data()` function. Copilot suggested using pandas to read the file, but the provided raw data was not formatted correctly. I modified the approach to handle the whitespace-separated fields, quoted text, and missing values in the dataset. I also corrected an incorrect import that Copilot generated. Copilot suggested `from turtle import pd`, but I recognized that the correct import was `import pandas as pd`.

I also modified the `clean_column_names()` function after reviewing Copilot's suggestion. Copilot generated code that stripped whitespace, converted column names to lowercase, and replaced spaces with underscores. I added `df = df.copy()` so that the function would work with a copy of the DataFrame rather than directly changing the original DataFrame.

This project helped me understand that data cleaning involves identifying different types of problems and applying appropriate rules to each one. For example, the raw dataset contained extra spaces in category names, missing prices or quantities, and negative quantities. I learned how pandas can help handle these problems using functions such as `dropna()`, `pd.to_numeric()`, and Boolean filtering.

I also learned that GitHub Copilot is useful as a starting point but does not replace understanding and testing the code. A specific example was the incorrect `from turtle import pd` import that Copilot generated. I had to recognize that the import was wrong and replace it with `import pandas as pd`. This showed me that AI-generated code should always be reviewed and tested before it is used.
