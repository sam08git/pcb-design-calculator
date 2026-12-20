# PCB Electrical Calculator

Estimates DC copper trace resistance, voltage drop and dissipation from geometry.

## Run

```sh
python calculator.py
python -m unittest -v
```

## Architecture

Input → validation / processing → output

## Files

- `calculator.py`
- `test_calculator.py`

## Scope and limitations

Uses copper resistivity at approximately 20°C. Does not calculate thermal rise, IPC current rating, impedance, safety clearance or manufacturing limits.

## Status

Independent learning portfolio prototype. See test instructions above. No employer material or claimed hardware validation.

[Engineering validation report](https://github.com/sam08git/sam08git/blob/main/VALIDATION.md)
