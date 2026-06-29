# Parallel Sum of Squares using Numba

A high-performance parallel implementation of the **sum of squares** computation using:

- Python
- NumPy
- Numba
- Multi-core CPU parallelism

## Features

- Uses `@njit(parallel=True)` for JIT compilation
- Multi-threaded execution with `prange`
- Thread-safe partial reduction
- Optimized for large arrays
- Cached compilation for faster repeated runs

Algorithm

The computation performed is the sum of squares of all input elements:

x₀² + x₁² + x₂² + ... + xₙ²

Each CPU thread independently computes a partial sum over its assigned portion of the input. After all threads finish, the partial sums are reduced to produce the final result.
## File Structure

```text
Pythoncodes/
├── n.py
└── README.md
```

## Installation

Install dependencies:

```bash
pip install numpy numba
```

## Usage

Run the program:

```bash
python n.py
```

## Example Output

```text
Sum of squares: 3.333328333335e+17
```

## Performance

This implementation uses parallel execution across CPU cores, making it significantly faster than standard Python loops for large datasets.

## Technologies Used

- Python
- NumPy
- Numba JIT Compiler

## Author

Arpan Murmu