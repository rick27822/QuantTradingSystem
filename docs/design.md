# System Design


## Goal

Build a quantitative trading research framework.


## Architecture


Python Layer:

- Data analysis
- Strategy research


C++ Layer:

- Order book
- Matching engine


## Data Flow

Market Data

↓

Data Processing

↓

Strategy

↓

Backtesting

↓

Performance Analysis