# 🌦️ Weather Data Cleaning & Temperature Analysis Using NumPy

A lightweight data cleaning and statistical analysis project built with Python and NumPy. This project processes raw historical temperature data (Vancouver), handles missing values using mean imputation, converts temperatures from Kelvin to Celsius, and computes key statistical metrics.

---

##  Features

- **Data Ingestion:** Loads raw CSV temperature data efficiently using `np.genfromtxt()`.
- **Missing Value Detection:** Identifies and counts `NaN` (missing) entries in the dataset.
- **Data Imputation:** Replaces missing values with the mean temperature to maintain dataset integrity.
- **Unit Conversion:** Converts temperature readings from **Kelvin (K)** to **Celsius (°C)** using the formula `°C = K - 273.15`.
- **Statistical Analysis:** Computes the overall **Mean** and **Standard Deviation** of the cleaned temperature data.

---

## 📂 Project Structure

```text
weather-data-cleaning-numpy/
│
├── src/
│   └── analysis.py       # Main Python script for data cleaning and analysis
├── temperature.csv       # Dataset file (required to run the script)
└── README.md             # Project documentation
```

---

## 🛠️ Technologies Used

- **Python 3.x**
- **NumPy**

---

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/md-zihad-coder/weather-data-cleaning-numpy.git](https://github.com/md-zihad-coder/weather-data-cleaning-numpy.git)
   cd weather-data-cleaning-numpy
   ```

2. **Install the required library:**
   ```bash
   pip install numpy
   ```

3. **Add the dataset:**
   Place your `temperature.csv` file in the root directory (or update the file path inside `src/analysis.py`).

4. **Run the script:**
   ```bash
   python src/analysis.py
   ```

---

## 📊 Workflow Overview

1. Load the Vancouver temperature column (in Kelvin) from `temperature.csv`.
2. Count total records and total missing (`NaN`) values.
3. Calculate the mean temperature ignoring `NaN` values (`np.nanmean`).
4. Fill all `NaN` entries with the calculated mean (`np.where`).
5. Convert the cleaned Kelvin array to Celsius.
6. Output the final **Mean (°C)** and **Standard Deviation (°C)**.

---

## 👤 Author

**MD. Zihad Islam**  
- GitHub: [@md-zihad-coder](https://github.com/md-zihad-coder)
