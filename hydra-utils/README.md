# hydra-utils

## Contents

`gencoh.py` is a Python script for generating an Abaqus cohesive
material definition with a trapezoidal TSL.

## Installation and running

The package requires Python 3.9 or newer. From the `hydra-utils` directory,
install it and run the `gencoh` command.

        $ python3 -m pip install .
        $ gencoh 0.00075 0.00975 0.0157 2600 > aba.inp

If [NumPy](https://numpy.org/) 1.10 or newer is already installed, you can
also run the script directly.

        $ python3 gencoh.py 0.00075 0.00975 0.0157 2600 > aba.inp

## Testing

Run unit tests from the `hydra-utils` directory.

        $ uv run --group test python -m pytest
