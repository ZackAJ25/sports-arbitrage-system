# Sports Arbitrage Detection System

## Project Overview

A Python-based quantitative sports analytics application designed to
collect, process, and analyze sportsbook odds to identify theoretical
arbitrage opportunities across multiple sportsbooks.

This project combines mathematics, probability, statistics, data
engineering, and software development to explore pricing inefficiencies
in sports betting markets.

The application is intended for educational, analytical, and simulated
research purposes.

## Project Objectives

- Collect sportsbook odds through an external API.
- Convert American odds into standardized decimal odds.
- Calculate implied probabilities.
- Identify theoretical pricing inefficiencies across sportsbooks.
- Store historical odds and analytical results.
- Evaluate theoretical returns through simulated testing.
- Develop an interactive data visualization dashboard.

## Mathematical Foundation

The project explores several quantitative concepts:

- American and decimal odds conversion
- Implied probability
- Arbitrage theory
- Return on investment (ROI)
- Numerical precision
- Risk analysis
- Statistical performance evaluation

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical calculations |
| Requests | API integration |
| SQLite | Data storage |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated testing |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |
| The Odds API | Sportsbook odds data |

## Project Structure

```text
sports-arbitrage-system/
├── src/
│   ├── __init__.py
│   ├── config.py
│   └── odds_math.py
├── tests/
├── data/
│   ├── raw/
│   └── processed/
├── dashboard/
├── notebooks/
├── docs/
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a local environment file:

```bash
cp .env.example .env
```

Replace the placeholder in `.env` with your own API key.

Run the application:

```bash
python main.py
```

## Development Roadmap

### Phase 1: Mathematical Foundations (Days 1-5)

- [x] Project environment setup
- [x] Secure API key configuration
- [x] American-to-decimal odds conversion
- [ ] Implied probability calculations
- [ ] Arbitrage mathematics
- [ ] Simulated return calculations
- [ ] Mathematical unit testing

### Phase 2: API Integration (Days 6-10)

- [ ] Retrieve sportsbook odds
- [ ] Process JSON responses
- [ ] Normalize odds data
- [ ] Implement error handling

### Phase 3: Detection Engine (Days 11-15)

- [ ] Match events and markets
- [ ] Compare sportsbook pricing
- [ ] Identify theoretical arbitrage opportunities
- [ ] Validate detection accuracy

### Phase 4: Database and Data Collection (Days 16-20)

- [ ] Design SQLite database
- [ ] Store historical odds
- [ ] Track analytical results
- [ ] Develop data collection workflows

### Phase 5: Dashboard and Simulation (Days 21-25)

- [ ] Build Streamlit dashboard
- [ ] Create interactive visualizations
- [ ] Conduct simulated testing
- [ ] Analyze performance metrics

### Phase 6: Testing and Documentation (Days 26-30)

- [ ] Expand automated testing
- [ ] Improve application reliability
- [ ] Refactor and optimize code
- [ ] Finalize project documentation

## Current Project Status

The project is currently in its initial development phase.

Completed functionality includes environment configuration, secure
credential loading, application environment verification, and
American-to-decimal odds conversion.

Live API integration, automated arbitrage detection, database storage,
and dashboard functionality are planned but not yet implemented.

## Limitations

Theoretical arbitrage calculations rely on mathematical assumptions
that may not hold in real-world markets.

Odds changes, market availability, settlement rules, transaction
costs, and data latency can affect actual outcomes.

This project does not place wagers or guarantee financial returns.

## Author

Developed by a mathematics student with interests in quantitative
analysis, sports analytics, data science, and software development.