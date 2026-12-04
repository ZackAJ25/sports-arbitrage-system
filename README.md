# Sports Betting Arbitrage System

## Project Overview

A Python-based sports betting analytics system designed to identify
theoretical arbitrage opportunities by collecting, comparing, and
analyzing odds across multiple sportsbooks.

This project combines mathematics, probability, data analytics,
software development, and financial modeling to build an automated
arbitrage detection system.

The project is being developed over a structured 30-day development
period.

## Project Objectives

- Collect real-time sports betting odds through an external API.
- Convert between American and decimal odds.
- Calculate implied probabilities and sportsbook margins.
- Identify theoretical arbitrage opportunities across sportsbooks.
- Calculate theoretical stake allocations, profits, and ROI.
- Store historical odds and arbitrage opportunities in a database.
- Develop an interactive dashboard for data visualization.
- Implement automated testing to ensure mathematical accuracy.
- Evaluate system performance through simulated paper testing.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Requests | API integration |
| SQLite | Database management |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated unit testing |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |
| The Odds API | Sports betting odds data |

## Current Features

### Odds Conversion

- American-to-decimal odds conversion.
- Decimal-to-American odds conversion.
- Consistent even-odds convention.
- Floating-point precision management.

### Input Validation

- Invalid numerical range detection.
- Unsupported data type detection.
- Boolean input rejection.
- NaN and infinity detection.
- Appropriate TypeError and ValueError exceptions.

### Software Reliability

- Python type hints.
- Comprehensive function docstrings.
- Parameterized unit testing.
- Floating-point tolerance comparisons.
- Round-trip conversion testing.
- Regression testing.

## Mathematical Foundations

### American-to-Decimal Odds

For positive American odds:

D = 1 + (A / 100)

For negative American odds:

D = 1 + (100 / |A|)

### Decimal-to-American Odds

For decimal odds greater than or equal to 2:

A = 100 × (D - 1)

For decimal odds between 1 and 2:

A = -100 / (D - 1)

Where:

- A = American odds
- D = Decimal odds

Decimal odds of 2.0 are represented as +100 American odds
under the project's convention.

## Project Structure

```text
sports-arbitrage-system/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   └── odds_math.py
│
├── tests/
│   └── test_odds_math.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dashboard/
├── notebooks/
├── docs/
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ZackAJ25/sports-arbitrage-system.git
cd sports-arbitrage-system
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a local `.env` file using `.env.example` as a template.

```bash
cp .env.example .env
```

Add your personal API key:

```text
ODDS_API_KEY=your_api_key_here
```

API keys are stored locally and excluded from version control
to protect sensitive credentials.

### 6. Run the Project

```bash
python main.py
```

## Automated Testing

The project uses Pytest to verify mathematical accuracy,
input validation, and consistent function behavior.

### Current Test Coverage

| Test Category | Test Cases |
|---|---:|
| American-to-decimal conversion | 10 |
| Decimal-to-American conversion | 10 |
| Invalid numerical ranges | 9 |
| Invalid data types | 10 |
| Nonfinite values | 6 |
| Round-trip conversions | 6 |
| Even-odds convention | 1 |
| **Total** | **52** |

**Current Test Results: 52/52 Passing**

### Running Tests

Run all automated tests:

```bash
python -m pytest
```

Run tests with detailed output:

```bash
python -m pytest -v
```

Run tests with minimal output:

```bash
python -m pytest -q
```

Stop after the first failed test:

```bash
python -m pytest -x
```

## Development Roadmap

| Phase | Timeline | Status |
|---|---|---|
| Mathematical Foundations | Days 1–5 | In Progress |
| API Integration and Data Collection | Days 6–10 | Planned |
| Arbitrage Detection Engine | Days 11–15 | Planned |
| Database and Automation | Days 16–20 | Planned |
| Dashboard and Paper Testing | Days 21–25 | Planned |
| Reliability and Documentation | Days 26–30 | Planned |

## Development Progress

### Day 1 — Project Setup and Foundations

- [x] Created GitHub repository.
- [x] Configured Python virtual environment.
- [x] Installed project dependencies.
- [x] Established project directory structure.
- [x] Configured secure API key management.
- [x] Implemented American-to-decimal odds conversion.
- [x] Created initial project documentation.

### Day 2 — Odds Conversion and Automated Testing

- [x] Implemented decimal-to-American odds conversion.
- [x] Added comprehensive input validation.
- [x] Implemented exception handling.
- [x] Addressed floating-point precision.
- [x] Added type hints and function docstrings.
- [x] Developed 10 automated test functions.
- [x] Verified all 52 automated test cases.
- [x] Updated project documentation.

### Day 3 — Implied Probability and Arbitrage Mathematics

- [ ] Implement implied probability calculations.
- [ ] Calculate sportsbook margins and overround.
- [ ] Establish mathematical arbitrage conditions.
- [ ] Develop automated tests for probability calculations.

## Future Enhancements

- Real-time odds monitoring.
- Cross-sportsbook market comparison.
- Historical arbitrage opportunity tracking.
- Automated opportunity notifications.
- Interactive analytics dashboard.
- Simulated bankroll and performance tracking.
- API request optimization.
- Expanded support for multiple sports and betting markets.

## Limitations and Disclaimer

This project is intended for educational, mathematical,
and software development purposes.

Theoretical arbitrage opportunities do not guarantee actual
profits due to factors including:

- Changing sportsbook odds.
- Betting limits.
- API delays.
- Market availability.
- Differences in sportsbook settlement rules.
- Bet rejection or cancellation.

The system is designed for research and simulated paper testing,
not automated real-money betting.

## Author

**Zachary Johnson**

Mathematics Student | McKendree University

Interests: Sports Analytics, Data Science, Financial Mathematics,
Probability, and Software Development.

GitHub: https://github.com/ZackAJ25