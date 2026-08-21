# Portfolio Risk & Volatility Forecasting
**Stage:** Problem Framing & Scoping (Stage 01)

## Problem Statement
Financial markets can experience periods of both low and high volatility, which can significantly affect the risk of an investment portfolio. A portfolio containing different assets, such as stocks, bonds, and gold, may behave differently as market conditions change. Understanding and forecasting these changes in portfolio volatility can help investors better manage their risk.
This project will investigate whether historical market data can be used to forecast short-term portfolio volatility and identify periods of elevated risk. The portfolio will initially consist of ETFs representing different asset classes, such as SPY (U.S. stocks), QQQ (technology-heavy stocks), TLT (U.S. Treasury bonds), and GLD (gold). Historical price and trading data will be used to calculate portfolio returns, volatility, and relationships between the assets.

## Stakeholder & User
The primary stakeholder is a portfolio risk manager responsible for monitoring the risk of an investment portfolio.
The risk manager would use the results to understand the portfolio’s current level of risk and whether volatility is expected to increase in the near future. This information could support decisions such as whether the portfolio requires closer monitoring or adjustments to its risk exposure.

## Useful Answer & Decision
This is primarily a predictive problem.
The project aims to produce an estimate of the portfolio’s future short-term volatility using historical market information.
The useful output could include:
* Current and historical portfolio volatility
* Forecasted short-term portfolio volatility
* Changes in correlations between assets
* Identification of periods of unusually high portfolio risk
* Visualizations showing portfolio risk over time
## Assumptions & Constraints
* Historical market data for the selected ETFs is available and reliable.
* The initial portfolio will consist of SPY, QQQ, TLT, and GLD.
* Daily historical market data will be used.
* The project will initially use approximately 10 years of historical data, such as 2015–2025.
* Historical market behavior may provide useful information about future volatility.
* The portfolio weights will initially be fixed so that changes in portfolio risk can be compared consistently over time.
## Known Unknowns / Risks
* Past market behavior may not accurately predict future volatility.
* Relationships between assets may change during different market conditions.
* Unexpected events, such as financial crises or major economic announcements, may cause volatility that historical data cannot predict.
* The selected ETFs may not represent every type of investment or portfolio.
## Lifecycle Mapping
Goal → Stage → Deliverable
- Define the portfolio risk problem and stakeholder → Problem Framing & Scoping (Stage 01) → Project scope and README
- Obtain historical market data → Data Acquisition → Raw ETF market dataset
- Clean and organize market data → Data Preprocessing → Cleaned dataset
- Understand historical portfolio behavior → Exploratory Data Analysis → Summary statistics and visualizations
## Repo Plan
* data/ — raw and processed market data
* src/ — reusable Python functions and project code
* notebooks/ — data exploration, analysis, feature engineering, and modeling notebooks
* docs/ — stakeholder-facing documentation, figures, and presentation materials