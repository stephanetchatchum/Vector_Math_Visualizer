# Vector Math Visualizer

A small Python project for exploring 2D vector math interactively.

## Overview

This project includes:

- `Vector.py`: A simple 2D vector class with operations for magnitude, dot product, angle between vectors, and 2D cross product.
- `visualizer.py`: An interactive Matplotlib-based visualizer with sliders to change vector components and display real-time vector properties.

## Features

- Visualizes two vectors from the origin in a 2D coordinate plane.
- Updates vector direction and length live using sliders.
- Displays computed values for:
  - Vector magnitude
  - Dot product
  - Angle between vectors (degrees)
  - 2D cross product scalar

## Files

- `Vector.py`
  - `Vector(x, y)`: Creates a 2D vector with `x` and `y` components.
  - `magnitude()`: Returns the vector length.
  - `dot(other)`: Returns the dot product with another `Vector`.
  - `angle_to(other)`: Returns the angle between this vector and another `Vector` in degrees.
  - `cross_2d(other)`: Returns the 2D cross product scalar.

- `visualizer.py`
  - Uses `matplotlib` and `numpy` to draw two vectors as arrows.
  - Creates slider controls for both vector component values.
  - Updates displayed values whenever slider positions change.

## Requirements

- Python 3.x
- `matplotlib`
- `numpy`

Install dependencies with:

```bash
pip install matplotlib numpy
```

## Usage

Run the visualizer:

```bash
python visualizer.py
```

A window opens showing the coordinate grid and two vectors. Adjust the sliders to change vector components and inspect the updated magnitude, dot product, angle, and cross product.

## Notes

- The angle calculation uses the dot product and returns degrees.
- The cross product is implemented for 2D vectors as a scalar value.
- The visualizer keeps the axes fixed between `-10` and `10` for both `x` and `y`.
