# Sales Data Cleaning and Preprocessing

#Short Summary of Changes
- Removed duplicate rows.
- Handled missing values:
  - Numeric columns filled with mean.
  - Categorical columns filled with "Unknown".
- Standardized text values (e.g., `customer_name`, `product_name`, `country`, `gender`) with proper capitalization.
- Converted date columns to a consistent `DD/MM/YYYY` format to display correctly in Excel.
- Renamed columns to lowercase with underscores for uniformity.
- Converted float numeric columns to integer where appropriate.
- Saved the cleaned dataset as `SalesData_Cleaned_v2.csv`.

#Problems Faced
- Unicode decoding errors** when reading the CSV (`UnicodeDecodeError`) solved using `encoding='latin1'`.
- Permission errors** while saving the cleaned CSV (`PermissionError`) solved by closing the file in Excel and using a new filename.
- Date column displaying ###### in Excel**, caused by either column width or Excel misinterpreting date strings. Solved by formatting dates as `DD/MM/YYYY` strings and ensuring column width is sufficient.
