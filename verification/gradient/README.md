# Hydrostatic stress gradient estimation for different
  mesh refiment strategies

### Abaqus job files:

- `bend_uniform.inp` uniform mesh refinement
- `bend_diagonal.inp` diagonal partition
- `bend_trapezoidal.inp` trapezoidal elements at transition
- `bend_mpc.inp` MPC (multi point constraints) at transition
- `hydra.f`: user subroutine
- `hydra.inc`: user subroutine include file

### Hydra generated files:

- `bend_*.jac`: auxiliary files for the computation of the inverse jacobian
  matrix

### Run instructions.

Here instructions for `bend_uniform`, analogous instructions hold for the
other files.

1. Generate the inverse Jacobian map

        $ abaqus datacheck j=bend_uniform
        $ abaqus python ../../abapython/mkjac.py bend_uniform

1. Run the analysis

        $ abaqus continue user=hydra.f j=bend_uniform

In the `results` directory the generated `*.jac` files are saved for reference.
