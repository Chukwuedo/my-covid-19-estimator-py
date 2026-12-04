# COVID-19 Infection Impact Estimator (Python)

An overly simplified COVID-19 infection impact estimator built for the [#BuildForSDG](https://buildforsdg.andela.com/) 2020 Cohort-1 Python assessment.

## What this project does

The estimator helps model the potential impact of COVID-19 on:

- **Healthcare capacity** — patient load vs. hospital bed and ventilator availability
- **Economic disruption** — job losses, cash flow constraints, and production impacts
- **Supply chain strain** — shortages of PPE, masks, and essential medical equipment

> The goal is to give leaders and planners a simple tool to think through the cascading effects of widespread infection on lives, health systems, and the economy.

## Project structure

```
├── src/
│   ├── __init__.py
│   └── estimator.py        # Core estimation logic
├── tests/
│   └── test_estimator.py   # Unit tests
├── pyproject.toml           # Project metadata & tool config
├── LICENSE
└── README.md
```

## Getting started

### Prerequisites

- Python 3.11 or later
- `pip` and `venv`

### Installation

```bash
# Clone the repository
git clone https://github.com/Chukwuedo/my-covid-19-estimator-py.git
cd my-covid-19-estimator-py

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate

# Install the package in development mode (with dev dependencies)
pip install -e ".[dev]"
```

### Running tests

```bash
pytest
```

### Linting

```bash
ruff check .
ruff format .
```

## Development

This project uses:

- **Ruff** for linting and formatting
- **pytest** for testing (with coverage reporting)
- **setuptools** for packaging (configured via `pyproject.toml`)

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run all checks
ruff check . && ruff format . && pytest --cov=src
```

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Background

This project originated as an eligibility assessment for the 2020 [#BuildforSDG](https://buildforsdg.andela.com/) program. The assessment challenged participants to build a simplified model addressing the real-world impact of COVID-19 on lives, health systems, supply chains, and the global economy.
