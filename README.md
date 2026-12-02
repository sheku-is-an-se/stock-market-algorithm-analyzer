# Stock Market Algorithm Analyzer

CPS 3440 — Analysis of Algorithms

## Overview

This project compares three algorithms for finding the maximum
historical gain in the S&P 500 index.

## Dataset

- Source: [Kaggle](https://www.kaggle.com/datasets/henryhan117/sp-500-historical-data)
- Records: 23,323
- Date range: December 1927 to November 2020
- Fields used: Date and Close

Download SPX.csv from Kaggle and place it in the data folder.

## Algorithms

| Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Divide and Conquer | O(n log n) | O(log n) |
| Kadane's Algorithm | O(n) | O(1) |

## Results

At 10,000 records, Kadane's algorithm was approximately
2,581 times faster than brute force.

![Runtime Comparison](figures/runtime_comparison.png)

![Memory Comparison](figures/memory_comparison.png)

## Technologies

- Python
- Pandas
- Matplotlib
- Unittest
- Git and GitHub

## Installation

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python src/app.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Run Benchmarks

```bash
python -m benchmarks.benchmark
python -m benchmarks.memory_benchmark
python -m benchmarks.visualize
```

## Project Structure

- src/ - Algorithm implementations and application
- data/ - Historical market data
- tests/ - Unit tests
- benchmarks/ - Performance experiments
- results/ - Experimental results
- figures/ - Performance charts
- docs/ - Project website
- presentation/ - Final presentation

## Resume Highlights

- Implemented and benchmarked three algorithms using 23,323 historical S&P 500 records.
- Demonstrated a 2,581x runtime improvement using Kadane's algorithm over brute force at 10,000 records.

## Project Website

[GitHub Pages](https://sheku-is-an-se.github.io/stock-market-algorithm-analyzer/)

## Author

Sheku Koroma — Computer Science

Individual CPS 3440 project.