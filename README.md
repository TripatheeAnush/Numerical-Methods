# Numerical Methods

Python implementations of numerical methods from my Numerical Methods lab.

## Contents

| Category | Methods | Files |
|----------|---------|-------|
| Root Finding | Bisection, Regula Falsi, Secant, Newton-Raphson | `bisection.py`, `regulafalsi.py`, `secant.py`, `nr.py` |
| Linear Systems | Gauss Elimination, Gauss-Jordan, Gauss-Seidel | `gauss_elimination.py`, `gauss_jordan.py`, `gauss_seidel.py` |
| Eigenvalues | Power Method | `power.py` |
| Interpolation and Curve Fitting | Lagrange, Newton's Forward, Least Squares | `lagarange_interpolation.py`, `newtons_forwardint.py`, `leastsq_method.py` |
| Numerical Integration | Trapezoidal, Simpson's 1/3, Simpson's 3/8, Boole's, Weddle's | `trapezoidals.py`, `simpson13.py`, `simpson38.py`, `boole.py`, `weddles.py` |
| ODEs | Runge-Kutta (1st and 2nd order), Runge-Kutta 4th order | `rk1andrk2.py`, `rk-4.py` |
| BVPs and PDEs | Shooting, Finite Difference (BVP), Heat, Laplace, Poisson | `shooting.py`, `fdm_bvp.py`, `heat_eqn.py`, `laplace_eqn.py`, `poisson.py` |

## Usage

```bash
python filename.py
```

Some programs need `numpy` and `matplotlib`:

```bash
python -m pip install numpy matplotlib
```
