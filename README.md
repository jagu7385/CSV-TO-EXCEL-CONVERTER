# CSV → Excel Converter

A simple and efficient command-line tool to convert **CSV files** into **Excel (.xlsx)** format.  
It also performs basic data cleaning such as handling missing values, column renaming, and date parsing.

Built using **Pandas** and **OpenPyXL**, this tool is useful for data preparation, reporting automation, and quick file conversions.

---

## ✨ Features

- ✔ Convert `.csv` → `.xlsx`
- ✔ Auto-clean data (trim spaces, fill missing values)
- ✔ Optional column renaming (`old:new` format)
- ✔ Automatic unique file naming (result_1.xlsx, result_2.xlsx…)
- ✔ Basic error handling & logging
- ✔ CLI-based and easy to use

---

## 📂 Project Structure
CSV-TO-EXCEL-CONVERTER/
│── converter.py
│── sample.csv
│── converter.log
└── output/

## Run the converter
python converter.py --input sample.csv --output output/result.xlsx

## Column renaming
python converter.py --input sample.csv --output output/result.xlsx --rename Name:FullName Age:Years
