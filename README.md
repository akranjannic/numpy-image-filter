# NumPy Image Processing – 3x3 Blur Filter

## Project Description

This project demonstrates basic digital image processing using Python, NumPy, SciPy, and Matplotlib.

A grayscale image is loaded and its pixel values are normalized between 0 and 1. A 3x3 averaging blur filter is then applied using NumPy array slicing without using nested loops.

## Features

- Load a grayscale image using SciPy.
- Convert pixel values from 0–255 to 0–1.
- Apply a 3x3 averaging blur filter.
- Use NumPy slicing and vectorized operations.
- Handle image boundaries using padding.
- Display original and blurred images side by side.
- Save the final visualization as a PNG file.

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Execute:

```bash
python assignment_1_1.py
```

## Output

The program displays the original grayscale image and the blurred image side by side.

It also saves the visualization as `image_filter_result.png`.

## Concepts Learned

- NumPy arrays and matrix operations
- Image normalization
- Pixel manipulation
- 3x3 averaging kernel
- Array slicing
- Vectorization
- Image visualization

## Author

Alok Kumar Ranjan
