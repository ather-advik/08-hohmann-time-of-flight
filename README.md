# hohmann-time-of-flight

A small two-body calculator for the coast time on a circular, coplanar Hohmann transfer.

## How it works

It finds the transfer ellipse semimajor axis (r₁ + r₂)/2 and returns half its orbital period: π sqrt(aₜ³/μ). Distances are measured from the central body’s center.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m hohmann_time_of_flight '{"r1_m":7000000,"r2_m":14000000}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The output is seconds. This calculates only transfer time; it does not calculate injection Δv or model eccentric starting orbits, inclination changes, perturbations, or finite burns.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
