# Milestone Split

Split a fixed creative project fee into milestone amounts that reconcile to the cent.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Provide integer `total_minor` and named `milestones` with integer `basis_points` summing to 10000. Amounts stay in the minor units you supply. Leftover units go to the highest remainders, with input order breaking ties. Taxes, fees and currency conversions are outside the calculation.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "total_minor": 10001,
  "milestones": [
    {
      "name": "Deposit",
      "amount_minor": 3333
    },
    {
      "name": "Review",
      "amount_minor": 3333
    },
    {
      "name": "Delivery",
      "amount_minor": 3335
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
