# PowerStats: Daily Power Consumption Analysis

A Python project that organizes, visualizes and summarizes the daily power consumption (kWh) of 45 days using descriptive statistics.

Built for **GEN211 Probability & Statistics, Lab #1 (Fall 2026)**.

**Student:** Peter Maged (ID: 240102953)

## Features

- Builds a frequency distribution table with 6 classes (class limits, boundaries, midpoints, and frequencies: absolute, relative and cumulative)
- Plots a histogram, frequency polygon and ogive for both class frequencies and relative frequencies
- Computes the mean, variance and standard deviation (population and sample) for raw and grouped data
- Cross-checks the raw-data mean and variances against NumPy's built-in functions
- Exports the results to CSV files and the figures to PNG images

## Requirements

- Python 3
- NumPy
- pandas
- Matplotlib

```bash
pip install numpy pandas matplotlib
```

## Usage

```bash
python lab1_frequency_distribution.py
```

The script prints the tables to the console, saves the CSV files and figures (overwriting existing ones), and then displays the plots.

## Project Structure

```
.
├── lab1_frequency_distribution.py   # Main script
├── LICENSE                          # MIT License
├── frequency_table.csv              # Generated frequency distribution table
├── mean_variance.csv                # Generated summary statistics
├── figures/                         # Generated charts
├── Lab1_Report.docx                 # Lab report (Word)
└── Lab1_Report.pdf                  # Lab report (PDF)
```

## Results

The data ranges from 64 to 110 kWh, giving a class width of 8.

### Frequency Distribution

| Class | Limits    | Midpoint | Frequency | Relative Freq. | Cumulative Freq. |
|:-----:|:---------:|:--------:|:---------:|:--------------:|:----------------:|
| 1     | 64 - 71   | 67.5     | 5         | 0.1111         | 5                |
| 2     | 72 - 79   | 75.5     | 8         | 0.1778         | 13               |
| 3     | 80 - 87   | 83.5     | 11        | 0.2444         | 24               |
| 4     | 88 - 95   | 91.5     | 12        | 0.2667         | 36               |
| 5     | 96 - 103  | 99.5     | 5         | 0.1111         | 41               |
| 6     | 104 - 111 | 107.5    | 4         | 0.0889         | 45               |

### Mean and Variance

| Measure                       | Raw Data | Grouped Data |
|:------------------------------|---------:|-------------:|
| Mean                          |  85.9333 |      86.3444 |
| Population variance (σ²)      | 124.6400 |     128.4425 |
| Sample variance (s²)          | 127.4727 |     131.3616 |
| Population std. deviation (σ) |  11.1642 |      11.3332 |
| Sample std. deviation (s)     |  11.2904 |      11.4613 |

The grouped-data values differ slightly from the raw values because each observation is replaced by its class midpoint.

## Charts

### Class Frequencies

![Histogram of class frequencies](figures/lab_1_histogram_frequency.png)
![Frequency polygon](figures/lab_2_polygon_frequency.png)
![Ogive of cumulative frequencies](figures/lab_3_ogive_frequency.png)

### Relative Frequencies

![Histogram of relative frequencies](figures/assignment_1_histogram_relative.png)
![Relative frequency polygon](figures/assignment_2_polygon_relative.png)
![Ogive of cumulative relative frequencies](figures/assignment_3_ogive_relative.png)

## License

This project is licensed under the [MIT License](LICENSE).
