# Optimization Algorithms in Python

A collection of optimization and operations research examples implemented in Python using libraries such as **PuLP**, **SciPy**, and **Google OR-Tools**.

The repository demonstrates how mathematical optimization techniques can be used to solve resource allocation, production planning, and combinatorial optimization problems.

## Overview

This project includes implementations of:

* Linear Programming (LP)
* Integer Linear Programming (ILP)
* Production Planning
* Farm Optimization
* 0/1 Knapsack Problem
* Alternative Optimal Solutions
* Dynamic Programming

## Project Structure

```text
optimization-python/
│
├── pulp/
│   ├── farm_optimization.py
│   └── production_planning.py
│
├── scipy/
│   ├── linear_programming.py
│   └── alternative_optimal_solution.py
│
├── ortools/
│   └── integer_programming.py
│
├── dynamic_programming/
│   └── knapsack.py
│
└── README.md
```

## Included Examples

* Farm Optimization

Maximize agricultural revenue while satisfying constraints such as water availability and labor capacity.

* Production Planning

Determine the optimal production quantities for multiple products under limited resources.

* Linear Programming with SciPy

Solve linear optimization problems using `scipy.optimize.linprog`.

* Alternative Optimal Solutions

Explore multiple optimal solutions for a linear programming model by adding additional constraints.

* Integer Programming with OR-Tools

Solve optimization problems where decision variables must be integers.

* 0/1 Knapsack Problem

Implement a dynamic programming solution to maximize profit while respecting a weight capacity constraint.

## Technologies

* Python 3
* PuLP
* SciPy
* Google OR-Tools

## Installation

Install the required dependencies:

```bash
pip install pulp scipy ortools
```

## Usage

Run any example directly:

```bash
python pulp/farm_optimization.py
```

or

```bash
python dynamic_programming/knapsack.py
```

## Learning Objectives

This repository is intended for educational purposes and demonstrates concepts including:

* Linear optimization
* Integer programming
* Dynamic programming
* Resource allocation
* Mathematical modeling
* Operations research using Python

## License

This project is licensed under the MIT License.
