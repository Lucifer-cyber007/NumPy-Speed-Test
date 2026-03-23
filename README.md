# ⚡ NumPy Speed Test

## Assignment Details
- **Date:** 20-02-2026
- **Topic:** Python Lists vs NumPy Arrays Performance Comparison

## Description
Compares Python lists vs NumPy arrays with 1M numbers across 5 operations and provides 3 key observations.

## Tests Performed
1. Element-wise Addition
2. Scalar Multiplication
3. Sum of All Elements
4. Squaring Each Element
5. Mean Calculation

## Key Observations
1. NumPy is significantly faster due to optimized C code under the hood
2. Speed difference is most pronounced in element-wise operations (vectorization)
3. NumPy is better for large-scale data due to contiguous memory storage

## How to Run
```bash
pip install numpy
python numpy_speed_test.py
```

## Requirements
- Python 3.6+
- NumPy
