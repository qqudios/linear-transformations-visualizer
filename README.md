# Linear Transformations Visualizer

A Python tool for visualizing 2D linear transformations using matrices.

## Description

This project visualizes linear transformations of points in 2D space using transformation matrices.

The program generates a grid of points, applies a transformation matrix, and visualizes how the geometry of the space changes.

This tool can help understand concepts from linear algebra such as:

- matrix transformations
- vector spaces
- coordinate transformations
- geometric interpretation of matrices

## Requirements

Python 3.10+

Required libraries:

- numpy
- matplotlib
- questionary

## Installation

Clone the repository:

```bash
git clone https://github.com/qqudios/linear-transformations-visualizer.git
```

Navigate to the project directory:

```bash
cd linear-transformations-visualizer
```

Install dependencies:

```bash
pip install numpy matplotlib questionary
```

## Usage

Run the program:

```bash
python main.py
```

The program performs the following steps:

1. The user selects one of two modes:
   - **Matrix input mode** – the user directly provides a transformation matrix.
   - **Vector mapping mode** – the user provides pairs of input and output vectors, from which the program computes the transformation matrix.

2. A grid of points in 2D space is generated.

3. The linear transformation defined by the matrix is applied to all points in the grid.

4. The original and transformed points are visualized to illustrate the geometric effect of the transformation.

## Project Structure

```text
transform_visualizer

main.py
config.py

input/
    matrix_input.py
    mode_selector.py
    vector_input.py

math_core/
    grid_generator.py
    matrix_builder.py
    transformations.py

visualization/
    axis_style.py
    limits.py
    plotter.py
```

## Author

Petr Uriupin
