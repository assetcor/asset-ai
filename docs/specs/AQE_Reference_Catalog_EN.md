# AQE Reference Catalog (EN)

Extrait texte du document Word. Le fichier Word reste la référence de lecture.
Revue S10.6 : `docs/specs/registre-v.json`, `docs/specs/ecarts.json`.

ASSET IA
AQE — Asset Quant Engine
Reference catalog: families, methods, calculations, dependencies and pitfalls
Item
Detail
Status
Framing document v0.1, before implementation in Cursor
Date
26 October 2026
Scope
20 quantitative families, 228 sub-domains, 58 candidate N3 engines
Documented pitfalls
497 family-level pitfalls (59 critical) and 95 cross-cutting pitfalls
Method
Synthesis of the reference literature; online verification, on 26 October 2026, of the most volatile regulatory parameters (Basel III / FRTB, HHI thresholds)
Disclaimer
Constants, thresholds and dates marked « to be sourced » must be verified at the primary source when each fiche is written. No result of this catalog constitutes investment advice.
Table of Contents
Word offers to update fields on opening: answer « Yes » to recompute page numbers. Section A.9 « Quick navigation » provides clickable links to each family.

Part A — Framework, principles and routing rules	5
A.1 Definition and scope	5
A.2 Legend and reading conventions	6
A.3 Standard fiche for a catalog entry	6
A.4 Selection rules: the routing pipeline	6
A.5 Common result envelope	7
A.6 Typed refusal codes	7
A.7 Cross-cutting principles to fix early	7
A.8 AQE golden rules	8
A.9 Quick navigation	8
Part B — Catalog by family	9
Family 1 — Financial Mathematics	11
F1 · Identity card	11
F1 · Sub-domains, tools and methods	11
F1 · Pitfalls and uses to avoid	13
F1 · Testable hypotheses and checks	14
F1 · Candidate N3 engines	14
F1 · Ownership rules and notes	14
Family 2 — Accounting and Financial Analysis	15
F2 · Identity card	15
F2 · Sub-domains, tools and methods	15
F2 · Pitfalls and uses to avoid	17
F2 · Testable hypotheses and checks	18
F2 · Candidate N3 engines	18
F2 · Ownership rules and notes	18
Family 3 — Corporate Valuation	19
F3 · Identity card	19
F3 · Sub-domains, tools and methods	19
F3 · Pitfalls and uses to avoid	21
F3 · Testable hypotheses and checks	22
F3 · Candidate N3 engines	23
F3 · Ownership rules and notes	23
Family 4 — Equities and Stock Markets	24
F4 · Identity card	24
F4 · Sub-domains, tools and methods	24
F4 · Pitfalls and uses to avoid	26
F4 · Testable hypotheses and checks	27
F4 · Candidate N3 engines	27
F4 · Ownership rules and notes	27
Family 5 — Bonds and Credit	28
F5 · Identity card	28
F5 · Sub-domains, tools and methods	28
F5 · Pitfalls and uses to avoid	30
F5 · Testable hypotheses and checks	31
F5 · Candidate N3 engines	31
F5 · Ownership rules and notes	31
Family 6 — Cryptocurrencies and Digital Assets	32
F6 · Identity card	32
F6 · Sub-domains, tools and methods	32
F6 · Pitfalls and uses to avoid	34
F6 · Testable hypotheses and checks	35
F6 · Candidate N3 engines	35
F6 · Ownership rules and notes	35
Family 7 — Commodities	36
F7 · Identity card	36
F7 · Sub-domains, tools and methods	36
F7 · Pitfalls and uses to avoid	38
F7 · Testable hypotheses and checks	39
F7 · Candidate N3 engines	39
F7 · Ownership rules and notes	39
Family 8 — Currencies and Forex	40
F8 · Identity card	40
F8 · Sub-domains, tools and methods	40
F8 · Pitfalls and uses to avoid	41
F8 · Testable hypotheses and checks	42
F8 · Candidate N3 engines	42
F8 · Ownership rules and notes	43
Family 9 — Portfolio and Asset Allocation	44
F9 · Identity card	44
F9 · Sub-domains, tools and methods	44
F9 · Pitfalls and uses to avoid	46
F9 · Testable hypotheses and checks	47
F9 · Candidate N3 engines	48
F9 · Ownership rules and notes	48
Family 10 — Statistics and Probability	49
F10 · Identity card	49
F10 · Sub-domains, tools and methods	49
F10 · Pitfalls and uses to avoid	52
F10 · Testable hypotheses and checks	53
F10 · Candidate N3 engines	53
F10 · Ownership rules and notes	54
Family 11 — Econometrics and Time Series	55
F11 · Identity card	55
F11 · Sub-domains, tools and methods	55
F11 · Pitfalls and uses to avoid	58
F11 · Testable hypotheses and checks	59
F11 · Candidate N3 engines	59
F11 · Ownership rules and notes	59
Family 12 — Forecasting and Simulation	60
F12 · Identity card	60
F12 · Sub-domains, tools and methods	60
F12 · Pitfalls and uses to avoid	63
F12 · Testable hypotheses and checks	64
F12 · Candidate N3 engines	64
F12 · Ownership rules and notes	64
Family 13 — Quantitative Microeconomics	65
F13 · Identity card	65
F13 · Sub-domains, tools and methods	65
F13 · Pitfalls and uses to avoid	68
F13 · Testable hypotheses and checks	68
F13 · Candidate N3 engines	69
F13 · Ownership rules and notes	69
Family 14 — Price and Quantity Indices	70
F14 · Identity card	70
F14 · Sub-domains, tools and methods	70
F14 · Pitfalls and uses to avoid	72
F14 · Testable hypotheses and checks	73
F14 · Candidate N3 engines	73
F14 · Ownership rules and notes	73
Family 15 — Quantitative Macroeconomics	74
F15 · Identity card	74
F15 · Sub-domains, tools and methods	74
F15 · Pitfalls and uses to avoid	76
F15 · Testable hypotheses and checks	77
F15 · Candidate N3 engines	77
F15 · Ownership rules and notes	77
Family 16 — Money and the Banking System	78
F16 · Identity card	78
F16 · Sub-domains, tools and methods	78
F16 · Pitfalls and uses to avoid	80
F16 · Testable hypotheses and checks	81
F16 · Candidate N3 engines	81
F16 · Ownership rules and notes	81
Family 17 — Economic and Monetary Policies	82
F17 · Identity card	82
F17 · Sub-domains, tools and methods	82
F17 · Pitfalls and uses to avoid	84
F17 · Testable hypotheses and checks	85
F17 · Candidate N3 engines	85
F17 · Ownership rules and notes	85
Family 18 — International Trade	86
F18 · Identity card	86
F18 · Sub-domains, tools and methods	86
F18 · Pitfalls and uses to avoid	89
F18 · Testable hypotheses and checks	89
F18 · Candidate N3 engines	90
F18 · Ownership rules and notes	90
Family 19 — Risk and Robustness	91
F19 · Identity card	91
F19 · Sub-domains, tools and methods	91
F19 · Pitfalls and uses to avoid	94
F19 · Testable hypotheses and checks	95
F19 · Candidate N3 engines	96
F19 · Ownership rules and notes	96
Family 20 — Optimization and Operations Research	97
F20 · Identity card	97
F20 · Sub-domains, tools and methods	97
F20 · Pitfalls and uses to avoid	100
F20 · Testable hypotheses and checks	101
F20 · Candidate N3 engines	101
F20 · Ownership rules and notes	101
Part C — Dependencies and tool ownership	102
C.1 Ownership rule	102
C.2 Register of settled ownership decisions	102
C.3 Original dependency tables	103
C.4 Dependency map by family	105
C.5 Register of owners by family	106
C.6 Most shared tools and implementation order	109
C.7 Graph loops and points of attention	109
Part D — Catalog of N3 engines	111
Part E — Register of testable hypotheses	114
Part F — Cross-cutting register of pitfalls and potential errors	118
F.1 Data and time	118
F.2 Conventions and definitions	118
F.3 Statistics and econometrics	119
F.4 Financial and economic models	120
F.5 Numerical and implementation	120
F.6 Agents, LLMs and governance	121
F.7 Regulatory and jurisdiction	121
F.8 Index of critical pitfalls by family	122
Part G — Register of constants, thresholds and parameters	125
Part H — Formulary of key calculations	128
Part I — Consistency audit and open points	132
I.2 Scopes to validate	132
Part J — Implementation plan	134
J.1 Layers	134
J.2 Definition of « done » for a fiche	134
J.3 Next steps	134
Annexes	135
Annex 1 — Acronyms	135
Annex 2 — Framing references by family	136

Part A — Framework, principles and routing rules
A.1 Definition and scope
AQE is Asset IA’s quantitative engine. Its purpose is to compute, test and evaluate economic and financial hypotheses using mathematical formulas, specialized methods and analysis engines.
The three levels
Level
Name
Definition
Examples
N1
Quantitative tools
Elementary, reusable formulas and calculations
Returns, ratios, elasticities, Laspeyres and Paasche indices, regressions, discounting
N2
Financial and economic methods
Coherent sets of tools answering a precise question
Buffett method, DCF, duration calculation, elasticity estimation
N3
Analysis engines
Systems that select and combine several methods to handle a complex problem
Valuing a company, analyzing inflation, measuring portfolio risk
Development objectives
	•	Keep the twenty families as the reference scope, without adding any for now, and enrich them progressively.
	•	For each family: sub-domains, formulas, methods, testable hypotheses, required data, dependencies between calculations.
	•	Define precisely which formula or method to use, in which circumstances, with which data, to answer which question, and when not to use it.
	•	Equip every method with checks, documented limits and, where needed, alternative methods.
	•	Build a modular, extensible and verifiable engine: calculations run in the backend, never invented by a language model.
	•	Provide structured, traceable results that Asset IA agents use for investigations, analyses and validations.
	•	Current priority: define the catalog and the selection rules before the full implementation in Cursor.
The twenty families
No.
Family
Role
N3 engines
F1
Financial Mathematics
Computational foundation called by every other family: time value of money, rates, returns, no-arbitrage pricing, root-finding solvers.
0
F2
Accounting and Financial Analysis
Normalize financial statements, compute aggregates and ratios, diagnose profitability, liquidity, structure, earnings quality and default risk.
2
F3
Corporate Valuation
Estimate the value of a company or security through several methods (cash flows, multiples, assets, investor, private, M&A) and expose the gap between methods.
1
F4
Equities and Stock Markets
Return, risk, factors, signals, microstructure, indices, options (uses), events, positioning, ETFs.
1
F5
Bonds and Credit
Bond pricing and rate sensitivity, curves, interest-rate models, spreads, default and loss models, issuer analysis, money markets, bond portfolios.
3
F6
Cryptocurrencies and Digital Assets
Taxonomy, data, tokenomics, on-chain and protocol valuation, DeFi (AMM, lending, perpetuals), crypto derivatives, specific risk, indicators, tax.
2
F7
Commodities
Contracts, forward curve and carry, price models, supply-demand fundamentals, metals, energy, agriculture, hedging, positioning.
2
F8
Currencies and Forex
Quotation conventions, forwards and basis, equilibrium value, return and risk, strategies, FX options, hedging, macro and currency crises, microstructure.
2
F9
Portfolio and Asset Allocation
Portfolio measurement, input estimation, modern theory and alternatives, strategic and tactical allocation, performance and attribution, rebalancing, dependence, sizing, total wealth, private assets.
3
F10
Statistics and Probability
I.i.d.
3
F11
Econometrics and Time Series
Handles temporal dependence.
3
F12
Forecasting and Simulation
F11 estimates and diagnoses; F12 produces forecasts and simulated paths, and evaluates them.
4
F13
Quantitative Microeconomics
Supply and demand, elasticities (the core of the family), consumer, producer, market power, games, information, public economics, labor, pricing and customer value, microeconometrics.
3
F14
Price and Quantity Indices
The choice of index formula is settled once here and reused by F1.8 (deflation), F2 (price-volume), F8.3 (real exchange rate) and F15 (GDP, inflation).
3
F15
Quantitative Macroeconomics
Structure and dynamics of the economy: national accounts, growth, cycle, inflation, labor, aggregate demand, structural models, indicators, demography, financial cycles, plausibility bounds.
4
F16
Money and the Banking System
Monetary and banking mechanics: aggregates, credit, bank balance sheets, soundness and liquidity, stress tests, systemic risk.
4
F17
Economic and Monetary Policies
Applies the tools of F15 and F16 to public policy decisions.
4
F18
International Trade
Flows of goods, services and capital between countries.
4
F19
Risk and Robustness
Two blocks.
5
F20
Optimization and Operations Research
Solving layer: formulates, chooses the solver, solves, certifies.
5
A.2 Legend and reading conventions
Term
Meaning
N1 / N2 / N3
Level of the catalog entry (tool, method, engine).
Owner
Family that defines the tool once. Other families call it; they never redefine it.
Severity C (Critical)
Pitfall that invalidates the result or makes it dangerous; the engine must refuse or raise a blocking alert.
Severity H (High)
Pitfall that clearly biases the result; mandatory alert in warnings.
Severity M (Medium)
Pitfall that degrades precision or readability; mention in limitations.
to be sourced
Value or threshold to verify at the primary source when writing the fiche.
heuristic
Indicator with no established causal or predictive foundation; can never be presented as a valuation or forecast.
exploratory
Recent or unvalidated method; output labeled and never used alone.
scope to be validated
Notion whose membership in the AQE scope remains to be decided.
F x.y
Cross-reference to sub-section y of family x.
A.3 Standard fiche for a catalog entry
Every tool (N1), method (N2) and engine (N3) is described by the same fiche, readable by humans and usable by agents.
Field
Content
id / level / family / sub-domain
Stable identifier, for example val.dcf.fcff.
Question answered
Written in natural language; used for routing.
Inputs
Variables, types, units, periodicity, currency, valid bounds.
Formula or algorithm
Mathematical definition and conventions (day count, compounding, etc.).
Testable hypotheses
Validity conditions, with the associated test when it exists.
When to use
Suitable contexts, asset types or data types.
When not to use
Explicit exclusions (for example DCF for a company without predictable flows).
Dependencies
N1 tools or N2 methods called, upstream data.
Checks
Input validation, output consistency, reference test cases.
Documented limits
Known biases, sensitivities, instabilities.
Alternatives
Fallback methods with the switching condition.
Output
Structured result following the common envelope.
Status
Specified, implemented or verified, with version.
A.4 Selection rules: the routing pipeline
Method selection follows a deterministic pipeline, not the free judgment of the LLM.
Step
Name
Content
1
Question qualification
The question type is classified (value, measure a risk, forecast, compare, test a hypothesis…) and linked to one or more families.
2
Inventory of available data
For each candidate method, required inputs are compared with what exists (series, financial statements, prices, frequency, minimum history).
3
Precondition filtering
A method is discarded if a blocking hypothesis fails (non-stationary series, history too short…). Tests come from the F10.4 registry.
4
Ranking of candidates
Relevance to the question, data quality, robustness level. Alternatives are kept.
5
Execution and checks
Backend computation, then post-computation checks.
6
Explainability
The result states why this method was chosen, why the others were discarded, and what would be missing to use a better one.

N3 engine rule
An N3 engine never uses a single method: it combines several (for example DCF, multiples and the Buffett method to value a company) and exposes the gaps between them.
A.5 Common result envelope
Every calculation returns the same structure, which makes results traceable for agents.
Field
Content
Origin
result
Value(s) with unit.
Core
method_id, version
Method identifier and formula / convention version.
Core
inputs_used
Inputs used and their source (timestamp, vintage, currency).
Core
assumptions
Assumptions retained, verified or not.
Core
checks
Checks passed, failed or not applicable.
Core
warnings, limitations
Alerts and documented limits.
Core
alternatives
Methods not retained and why.
Core
trace
Intermediate sub-calculations.
Core
robustness
Dominant sensitivities, stability, agreement between methods.
Added F19.11
confidence_status
Discrete status {high, medium, low, not computable} published with its components.
Added F19.11
A.6 Typed refusal codes
Code
Case
Expected response
INPUT_INVALID
Input outside type, unit, bounds or format.
Correct the input.
PRECONDITION_FAILED
A blocking hypothesis fails (stationarity, g < r, convexity…).
Alternative method proposed.
INSUFFICIENT_DATA
History or sample too short.
Less demanding method, or widened interval.
NON_CONVERGENCE
Root solver, YTM, implied vol, MCMC not converged.
Other solver, bounds, multi-start.
OUT_OF_DOMAIN
Result outside validity domain (g ≥ r, zero denominator, extrapolation).
Refusal; cited plausibility bound.
AMBIGUOUS_INPUT
Input open to several interpretations (day count, currency, nominal/real).
Ask for clarification; no silent default.
A.7 Cross-cutting principles to fix early
Principle
Rule
Conventions
Rates (simple or compound, nominal or effective), day count, arithmetic or log returns, reference currency, time zones, calendars, annualization (252 / 365).
Missing data
Refuse, interpolate or degrade explicitly; never fill silently. Every treatment is written in checks and warnings.
Dependency graph
A single N1 tool per formula, reused everywhere, to avoid divergence between families.
Reference test sets
Manual or literature-based examples for each tool, before any code.
Versioning
A change of formula or convention creates a new version; old results remain reproducible.
Regulatory parameterization
Regulatory formulas and thresholds parameterized by text, jurisdiction and version; never hard-coded.
Point-in-time
Data dated by publication date and vintage; no revised data used to simulate the past.
Forecast archiving
Immutable forecast log for ex post evaluation.
A.8 AQE golden rules
	•	An agent never quotes a figure that does not come from the result envelope.
	•	No calculation is invented or « reasoned » by the language model: every calculation runs in the backend.
	•	Method choice follows the deterministic routing pipeline, not the free judgment of the LLM.
	•	Explicit failure rather than silent fallback; every refusal carries a typed code and its cause.
	•	Every forecast carries its baseline, skill score and interval coverage; every stress is a conditional projection, not a forecast.
	•	Any signal, factor or strategy resulting from exploration goes through multiple-testing corrections (F10.5) and a backtest protocol.
	•	Heuristics, regime indicators and exploratory methods are labeled as such in the output.
	•	N3 engines never rely on a single method: they combine several and expose the gaps.
	•	ES is the main tail-risk measure; VaR is reported but never aggregated by addition.
	•	Engine results do not constitute investment advice.
A.9 Quick navigation
Click a link to reach the corresponding family or part.
F1 Financial Mathematics   ·   F2 Accounting and Financial Analysis   ·   F3 Corporate Valuation   ·   F4 Equities and Stock Markets   ·   F5 Bonds and Credit   ·   F6 Cryptocurrencies and Digital Assets   ·   F7 Commodities   ·   F8 Currencies and Forex   ·   F9 Portfolio and Asset Allocation   ·   F10 Statistics and Probability   ·   F11 Econometrics and Time Series   ·   F12 Forecasting and Simulation   ·   F13 Quantitative Microeconomics   ·   F14 Price and Quantity Indices   ·   F15 Quantitative Macroeconomics   ·   F16 Money and the Banking System   ·   F17 Economic and Monetary Policies   ·   F18 International Trade   ·   F19 Risk and Robustness   ·   F20 Optimization and Operations Research
Part B   ·   Part C — Dependencies   ·   Part D — N3 engines   ·   Part E — Hypotheses   ·   Part F — Cross-cutting pitfalls   ·   Part G — Constants   ·   Part H — Formulary   ·   Part I — Audit   ·   Part J — Plan   ·   Annexes

Part B — Catalog by family
Each family follows the same template: identity card, sub-domains with N1 tools and N2 methods, pitfalls and uses to avoid (with severity), testable hypotheses, candidate N3 engines, ownership rules.
Family
Sub-domains
Pitfalls
of which critical
N3 engines
Calls (upstream)
F1 — Financial Mathematics
10
28
5
0
None (foundation family)
F2 — Accounting and Financial Analysis
12
19
3
2
F1 (discounting), F14 (price-volume-mix), F16.4 (banking regulatory ratios), F10 (tests, Benford)
F3 — Corporate Valuation
10
28
4
1
F1 (discounting), F2 (aggregates), F9.3 (CAPM), F10.6 / F11 (beta), F5 (cost of debt, Merton), F12.9 (Monte Carlo), F15.11 (plausibility bounds), F19 (tornado)
F4 — Equities and Stock Markets
12
22
4
1
F1.5 (returns), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (multiple-testing corrections), F10.6 (regression), F11.4 (GARCH, EWMA), F11.6 (cointegration), F19 (drawdown)
F5 — Bonds and Credit
10
24
2
3
F1 (discounting, interpolation), F2 (ratios), F10.2 (copulas), F13.11 (survival), F15 / F17 (r*, public debt), F20 (calibration)
F6 — Cryptocurrencies and Digital Assets
10
24
4
2
F4.1 (OHLC vol), F4.7 (impact), F1.7 (options), F7.2 (carry), F10.2 (EVT), F19
F7 — Commodities
12
21
2
2
F1.7 (options), F4.1 (OHLC vol), F4.6 (backtest protocol), F5 (real rates), F8 (currencies), F11 (cointegration), F12.9 (Monte Carlo, LSM), F13.2 (elasticities), F18 (terms of trade)
F8 — Currencies and Forex
9
19
1
2
F1.5 (returns), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (carry), F13.2, F14.9 (PPP), F15, F18
F9 — Portfolio and Asset Allocation
11
28
2
3
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utility), F19 (drawdown, CVaR), F20 (solvers)
F10 — Statistics and Probability
12
40
8
3
F11 (stationarity), F20 (convexity, solvers)
F11 — Econometrics and Time Series
14
34
3
3
F10 (tests, bootstrap, HAC, regression)
F12 — Forecasting and Simulation
13
27
3
4
F10, F11, F13, F15
F13 — Quantitative Microeconomics
12
22
2
3
F1.2 (discounting), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
F14 — Price and Quantity Indices
12
21
2
3
F1.8 (deflation), F10 (hedonic regression)
F15 — Quantitative Macroeconomics
11
22
2
4
F11 (Kalman, HP, regimes), F12.8 (nowcasting), F14 (indices), F13
F16 — Money and the Banking System
10
22
3
4
F5 (duration, rates, credit), F11.6 (cointegration), F12.11 (scenarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
F17 — Economic and Monetary Policies
11
20
2
4
F15.3 and F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
F18 — International Trade
12
23
1
4
F8 (exchange rates), F13.2 (elasticities), F14.9 (terms of trade, PPP), F15.1 (input-output), F17.6 (debt dynamics form), F10.6 / F11.9 (PPML, DiD)
F19 — Risk and Robustness
14
31
4
5
F1.7 (Greeks), F4.7 (liquidity), F5 (DV01, CS01, credit), F10.2 (copulas, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
F20 — Optimization and Operations Research
11
22
2
5
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (curves), F10.8 (Higham), F12.9

How to read the pitfall tables
Sev. = severity: Critical (the engine must refuse or block), High (mandatory alert in warnings), Medium (mention in limitations).
The countermeasure is the check or alternative method that the fiche must build in.
Family 1 — Financial Mathematics
F1 · Identity card
Item
Content
Role
Computational foundation called by every other family: time value of money, rates, returns, no-arbitrage pricing, root-finding solvers. No N3 engine: this family is a foundation layer.
Calls (upstream)
None (foundation family)
Called by (downstream)
F2 (forecasting models), F3, F4, F5, F6.7, F7.4, F8.6, F9, F19
Owner of
	•	Discounting and discount factors
	•	Returns and rate conversions
	•	Day-count conventions and calendars
	•	Option and elementary derivative pricing (BSM, Black-76, Bachelier, binomial, Greeks, implied vol)
	•	Root-finding solvers (Newton, Brent, bisection)
Content
10 sub-domains · 28 pitfalls (5 critical) · 0 N3 engine(s)
F1 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
1.1
Conventions and foundations (to be fixed first)
	•	simple, compound, continuous rates
	•	nominal vs effective
	•	rate conversion (equivalent, proportional)
	•	compounding and discount factors
	•	day counts: 30/360 US, 30E/360, Act/360, Act/365F, Act/Act ISDA, Act/Act ICMA
	•	calendars; business-day conventions: Following, Modified Following, Preceding
—
Every rate carries its compounding, day count and calendar.
1.2
Time value and investment decisions
	•	PV, FV, NPV, IRR, MIRR
	•	XNPV, XIRR (irregular cash flows)
	•	profitability index
	•	simple and discounted payback
	•	equivalent annual annuity (EAA)
	•	choice between projects (NPV vs IRR)
	•	capital rationing
	•	lease vs buy
	•	TCO
Checks: consistency of cash-flow signs, uniqueness of the root.
1.3
Annuities and perpetuities
	•	constant annuity (beginning or end of period)
	•	growing annuity
	•	perpetuity
	•	growing perpetuity (Gordon, requires g < r)
—
Check g < r; limit case r → 0.
1.4
Loans and amortization
	•	monthly payment
	•	amortization schedule (constant payments, straight-line, bullet, deferred)
	•	legal APR (TEG / TAEG)
	•	floating rate
	•	total cost of credit
	•	early repayment
	•	borrowing capacity
—
Rounding and actual vs fixed day counts to be parameterized by jurisdiction.
1.5
Returns and performance measurement
	•	simple, log, cumulative, annualized return
	•	arithmetic vs geometric mean
	•	total return (dividends reinvested)
	•	real return (exact Fisher)
	•	currency return (FX compounding)
	•	excess return
	•	TWR (time-weighted)
	•	MWR (money-weighted)
	•	Dietz and Modified Dietz
Called by F4, F9, F19.
1.6
Rates, forwards, curve (primitives)
	•	spot rates and implied forwards
	•	discount factors
	•	interpolation: linear, log-linear on discount factors, cubic spline, monotone convex
—
Curve fitting (Nelson-Siegel, bootstrapping) is in F5.3 and calls these primitives.
1.7
No-arbitrage pricing and elementary derivatives
	•	forward and futures (cost of carry)
	•	put-call parity
	•	Black-Scholes-Merton (with dividends)
	•	Black-76
	•	Bachelier (low or negative rates)
	•	CRR binomial tree (European, American)
	•	Greeks
	•	implied volatility (numerical inversion)
—
Derivatives have no dedicated family. Uses: F4.9 equities, F5 rates, F6.7 crypto, F7.4 commodities, F8.6 FX, F19 risk.
1.8
Inflation and purchasing power
	•	deflation
	•	real rate
	•	real value of a cash flow
	•	indexation
—
The choice of index is settled in F14; only its application is here.
1.9
Savings, retirement, elementary actuarial (scope to be validated)
	•	target capital
	•	periodic contribution
	•	life annuities
	•	simple actuarial value
—
Scope to be validated (boundary with F9.5 and F15.9).
1.10
Numerical foundation
	•	root-finding solvers: Newton, Brent, bisection
	•	tolerances
	•	detection of non-convergence and multiple roots
	•	rounding
—
Optimization solvers are in F20.
F1 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F1-P01
Critical
1.2
IRR on non-conventional cash flows
Several sign changes: multiple roots (Descartes) or none
Count sign changes; switch to NPV or MIRR; refuse IRR if not unique
F1-P02
High
1.2
IRR to rank mutually exclusive projects of different size or duration
Ignores scale; assumes reinvestment at the IRR
Incremental NPV; EAA for different durations
F1-P03
Medium
1.2
Simple payback period
Ignores time value and later cash flows
Discounted version; label « heuristic »
F1-P04
Critical
1.2
Spreadsheet-style NPV function applied to a t=0 initial flow
The function discounts the first flow by one period: result shifted by a factor (1+r)
Explicit t=0 / t=1 convention in the input; reference test
F1-P05
High
1.2
XIRR/XNPV with a forced 365-day basis
Fixed Act/365 ≠ contract convention
Parameterizable day count, cited in trace
F1-P06
High
1.1
Mixing nominal and effective rates or different periodicities
Annual rate applied to monthly flows: error of several percent in value
Testable hypothesis « rate periodicity = flow periodicity »; explicit conversion
F1-P07
High
1.1
Ignoring day count and end-of-month rule
Act/360 vs Act/365: about 1.4% difference in interest; leap years
Mandatory basis in the envelope; golden tests on leap-year dates
F1-P08
Medium
1.1
Business days and holidays not handled
Shifted payment date, wrong interest
Versioned calendars per market; Modified Following by default
F1-P09
Critical
1.3
Gordon with g ≥ r
Infinite or absurd negative value
Refuse OUT_OF_DOMAIN; g ≤ potential nominal growth bound (F15.11)
F1-P10
High
1.3
Annuity when r → 0
Division by zero or instability
Limit case n·PMT; property test
F1-P11
High
1.4
APR (TEG/TAEG) computed without all fees or the right day counts
Real cost understated, non-compliant
Jurisdiction parameters; mandatory fees included; legal rounding
F1-P12
Medium
1.4
Payment rounded then non-zero final balance
Cumulative rounding residual
Adjust the last instalment; decimal arithmetic
F1-P13
Critical
1.5
Arithmetic mean to project a compounded return
Volatility drag: overstates terminal wealth (≈ σ²/2 per year)
Geometric for wealth; arithmetic for one-period expectation
F1-P14
High
1.5
Inconsistent annualization (252 vs 365 days)
Equities 252, crypto 365
Annualization frequency in the input; default by asset class
F1-P15
High
1.5
MWR to judge a manager who does not control flows
Client cash-flow timing contaminates
TWR for the manager, MWR for the investor
F1-P16
Medium
1.5
Adding simple returns across periods
Not additive
Log returns or geometric chaining
F1-P17
High
1.5
Real return = nominal − inflation
Error grows with high rates/inflation
Exact Fisher (1+n)/(1+π) − 1
F1-P18
High
1.5
Currency return = local return + FX return
Cross term ignored
(1+r_loc)(1+r_fx) − 1
F1-P19
High
1.6
Linear interpolation on rates
Discontinuous or negative forwards
Log-linear on discount factors or monotone convex; forward test
F1-P20
Medium
1.6
Extrapolation beyond the observed curve
No market information
Refuse or flag; UFR in F5.3
F1-P21
Critical
1.7
Black-Scholes on American options with large discrete dividends
Early exercise not modeled
Binomial or PDE; alert above a dividend threshold
F1-P22
High
1.7
Lognormal Black-76 with negative rates
Underlying assumed strictly positive
Bachelier or shifted lognormal
F1-P23
High
1.7
Historical volatility used as a pricing parameter
The market prices on implied vol
Implied vol; if historical, label it
F1-P24
Medium
1.7
Implied-vol inversion outside arbitrage bounds or deep ITM/OTM
Vega ≈ 0: non-convergence
Check arbitrage bounds; bracketed Brent; NON_CONVERGENCE code
F1-P25
High
1.7
Put-call parity or BSM ignoring dividends and borrow cost
Wrong forward
Forward = S·e^((r−q)T), implied q
F1-P26
High
1.8
Deflating with an unsuitable index (CPI for a sector flow)
Purchasing power ≠ real cost of the flow
Index chosen via F14 and documented
F1-P27
High
1.10
Newton without safeguards
Divergence, non-physical root
Bracketed Brent; tolerances; multiple-root detection
F1-P28
Medium
1.10
Binary floats for money amounts
Cumulative rounding errors
Decimal for currency; comparison tolerance
F1 · Testable hypotheses and checks
	•	consistency of cash-flow signs
	•	uniqueness of the root
	•	g < r
	•	rate periodicity consistent with flow periodicity
	•	no arbitrage (decreasing discount factors)
F1 · Candidate N3 engines
No N3 engine: the family is a foundation called by all the others.
F1 · Ownership rules and notes
	•	Ownership rule: each N1 tool lives in a single family; the others call it.
	•	Derivatives have no dedicated family: no-arbitrage pricing in F1.7, uses in the consuming families.
Family 2 — Accounting and Financial Analysis
F2 · Identity card
Item
Content
Role
Normalize financial statements, compute aggregates and ratios, diagnose profitability, liquidity, structure, earnings quality and default risk.
Calls (upstream)
F1 (discounting), F14 (price-volume-mix), F16.4 (banking regulatory ratios), F10 (tests, Benford)
Called by (downstream)
F3 (aggregates, FCFF), F5.8 (issuer analysis), F12.8 (corporate forecasting), F13.10 (CAC/LTV)
Owner of
	•	Aggregates (EBITDA, NOPAT, FCFF, working capital, net debt)
	•	Profitability, liquidity, solvency ratios
	•	DuPont decomposition
	•	Distress and accounting-quality scores
	•	Operating leverage and break-even
Content
12 sub-domains · 19 pitfalls (3 critical) · 2 N3 engine(s)
F2 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
2.1
Financial statement normalization
—
	•	reclassification (functional vs financial balance sheet)
	•	intermediate management balances
	•	cash flow statement (direct and indirect methods)
	•	adjustments: IFRS 16, finance leases, provisions, deferred taxes, exceptionals, pensions, R&D, share-based compensation
	•	earnings normalization (quality of earnings)
	•	LTM / TTM restatement
Checks: balance sheet balances, cash-flow/balance-sheet reconciliation, units (thousands/millions), currency, signs, restatement detection.
2.2
Aggregates and balances
	•	EBITDA, EBITDAR, EBIT, NOPAT
	•	cash flow from operations (CAF)
	•	working capital requirement (BFR) and normative BFR
	•	net working capital (FRNG)
	•	net debt
	•	invested capital, capital employed
	•	FCFF, FCFE, FCF
—
Definitions fixed once; called by F3.
2.3
Profitability
	•	margins (gross, operating, net, EBITDA, FCF)
	•	ROE, ROA, ROCE, ROIC
	•	cash conversion
	•	DuPont decomposition (3 and 5 factors)
	•	financial leverage effect
ROIC compared with WACC (F3).
2.4
Liquidity and operating cycle
	•	current, quick and cash ratios
	•	DSO, DIO, DPO
	•	cash conversion cycle
	•	BFR in days of sales
—
Seasonality to be handled.
2.5
Solvency and financial structure
	•	debt / equity
	•	net debt / EBITDA
	•	interest coverage (EBIT, EBITDA)
	•	DSCR
	•	FFO / debt
	•	debt / CAF
	•	financial autonomy
—
Explicit pre/post IFRS 16 version.
2.6
Efficiency
turnover of assets, inventory, receivables, fixed assets
—
Period-average vs period-end convention to be fixed.
2.7
Growth
	•	CAGR
	•	horizontal and vertical (common-size) analysis
	•	sustainable growth rate (ROE × retention) and internal growth
decomposition: organic / external / currency growth
—
2.8
Operating leverage and break-even
	•	contribution margin
	•	break-even point
	•	margin of safety
	•	DOL, DFL, DTL
	•	direct costing vs full costing
	•	ABC
—
2.9
Distress and accounting-quality scores
—
	•	Altman Z (original manufacturing, Z′ private, Z″ non-manufacturing and emerging)
	•	Ohlson
	•	Zmijewski
	•	Springate
	•	Taffler
	•	French scores (Conan-Holder, Banque de France)
	•	Piotroski F-score
	•	Beneish M-score
	•	Sloan accruals
Treat as indicators, not evidence. Benford’s law: screening only (F10.12).
2.10
Sector-specific analysis
	•	Banks: NIM, cost-to-income, CET1, NPL, coverage ratio, LCR, NSFR, RWA density, ROTE (owned by F16.4)
	•	Insurance: combined ratio, loss ratio, SCR ratio (Solvency II)
	•	Real estate: FFO, AFFO, LTV, ICR, occupancy rate
	•	SaaS: ARR, NRR, churn, CAC/LTV, Rule of 40, burn multiple
	•	Retail: LFL, sales per m²
	•	Utilities: RAB
	•	Mining: AISC
—
Classic industrial ratios are invalid for financial institutions.
2.11
Financial statement forecasting
—
	•	three linked statements model
	•	percent-of-sales
	•	external financing need (EFN)
	•	pro forma
Link to F12.8 (driver-based approach).
2.12
Analytical bridges
—
	•	EBITDA bridge
	•	price-volume-mix analysis (F14.11)
	•	budget variance analysis
—
F2 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F2-P01
Critical
2.9
Original Altman applied to a bank, insurer or services company
Coefficients calibrated on listed US manufacturers
Choose Z / Z′ / Z″ by profile; refuse out of sample; label « indicator, not evidence »
F2-P02
High
2.9
Score thresholds used as a verdict
Scores are dated and country/sector dependent
Show score + zone + calibration; compare with market PDs (F5.6, F5.7)
F2-P03
High
2.9
Beneish M-score outside its scope
Threshold calibrated on US manufacturers; false positives
Screening only; complement with Sloan accruals
F2-P04
Medium
2.9
Benford as proof of fraud
Not applicable to small or bounded series
Label as screening (F10.12)
F2-P05
High
2.1
Mixing accounting standards (IFRS / US GAAP, FIFO / LIFO)
Non-comparable aggregates
Normalize or flag non-comparability
F2-P06
Critical
2.1
Ignoring IFRS 16 in net debt / EBITDA
EBITDA inflated and debt altered depending on the framework
Explicit pre/post IFRS 16 version; EBITDAR to compare
F2-P07
High
2.1
Mixed units (thousands/millions) and currencies
Invisible factor of 1000
Unit check at input; balance sheet / P&L consistency checks
F2-P08
High
2.1
Undetected restatements and pro forma figures
Non-homogeneous series
Vintage of accounts (point-in-time); restatement flag
F2-P09
High
2.1
TTM built by adding quarters without rebasing
Seasonality and scope changes
LTM = fiscal year + current YTD − prior YTD; constant scope
F2-P10
Critical
2.2
Ratios with zero or negative denominator (ROE with negative equity)
Reversed sign = apparent good performance
OUT_OF_DOMAIN or « not meaningful » ratio
F2-P11
High
2.2
EBITDA presented as a cash-flow proxy
Ignores working capital, capex, taxes, interest
Always accompany with FCF and cash conversion
F2-P12
Medium
2.6
Ratios on period-end vs average
Large differences under strong growth
Parameterized convention; default average
F2-P13
High
2.10
Industrial ratios (BFR, net debt/EBITDA) on banks or insurers
Debt is an input for financial institutions
Route to F16.4 or sector ratios
F2-P14
Medium
2.10
Heterogeneous definitions (ARR, churn, LFL)
Company-specific
Document the definition; compare only if identical
F2-P15
High
2.7
CAGR on zero or negative base, or two points only
Undefined or misleading; ignores the path
Refuse; also provide the log-linear slope
F2-P16
High
2.7
Total growth confused with organic growth
M&A and FX distort performance
Organic / scope / currency decomposition
F2-P17
Medium
2.8
Break-even with a linear cost structure assumption
Stepped costs, product mix
Mix-based calculation; sensitivity
F2-P18
High
2.11
Percent-of-sales model for a fixed-cost company or one changing scale
Linearity is false
Separate fixed and variable; sensitivity
F2-P19
Medium
2.12
EBITDA bridge without treatment of the price × volume cross term
Arbitrary allocation
Explicit choice: sequential, symmetric or Shapley (F14.11)
F2 · Testable hypotheses and checks
	•	comparability of standards (IFRS vs US GAAP, FIFO vs LIFO)
	•	seasonality
	•	non-zero positive denominators
	•	no strong unadjusted external growth
	•	consistent units and currency
F2 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Full financial diagnostic
Profitability, liquidity, structure, earnings quality, default risk
F2.1–2.10, F3.1 (WACC), F5.6, F19.11
Earnings quality and manipulation detection
Accruals, Beneish, Piotroski, Benford (screening), adjustments
F2.1, F2.9, F10.12
F2 · Ownership rules and notes
	•	CET1, LCR, NSFR, RWA and leverage ratio are owned by F16.4; F2.10 calls them.
	•	Price-volume-mix decomposition: owner F14.11, called by F2.12.
Family 3 — Corporate Valuation
F3 · Identity card
Item
Content
Role
Estimate the value of a company or security through several methods (cash flows, multiples, assets, investor, private, M&A) and expose the gap between methods.
Calls (upstream)
F1 (discounting), F2 (aggregates), F9.3 (CAPM), F10.6 / F11 (beta), F5 (cost of debt, Merton), F12.9 (Monte Carlo), F15.11 (plausibility bounds), F19 (tornado)
Called by (downstream)
F2 (ROIC vs WACC), F4 (market valuation), F5.8, F19.11
Owner of
	•	WACC
	•	DCF (FCFF, FCFE, APV), DDM
	•	Terminal value
	•	Multiples and comparables
	•	LBO
	•	Football field
Content
10 sub-domains · 28 pitfalls (4 critical) · 1 N3 engine(s)
F3 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
3.1
Cost of capital
	•	CAPM (tool owned by F9.3)
	•	beta: regression (F10.6), Hamada unlevering / relevering, sector beta, bottom-up, Blume and Vasicek adjustments
	•	risk premium: historical, implied
	•	country risk premium
	•	size premium
	•	Fama-French 3 or 5 factors
	•	build-up for private companies
	•	cost of debt: YTM, synthetic rating-based spread
target vs actual WACC
Check: value / capital structure circularity (iteration or APV).
3.2
Cash-flow discounting
—
	•	FCFF DCF (WACC)
	•	FCFE DCF (Ke)
	•	APV
	•	capital cash flows
	•	DDM: Gordon, 2-stage, H-model, 3-stage
	•	residual income / EVA / Edwards-Bell-Ohlson
	•	probability-weighted multi-scenario DCF
	•	mid-year convention
	•	Terminal value: Gordon, exit multiple, value driver NOPAT×(1 − g/RONIC)/(WACC − g), convergence / fade
Checks: g < risk-free rate and ≤ nominal GDP growth; share of TV in EV; terminal ROIC vs WACC; implied multiples; WACC × g sensitivity.
3.3
Relative methods
	•	calendarization
	•	LTM / NTM
	•	mean, median, trimmed mean
	•	multiple regression (P/B vs ROE, EV/Sales vs margin and growth)
	•	illiquidity discount
	•	control premium
	•	holding discount
	•	trading comparables
	•	precedent transactions
	•	multiples: P/E, EV/EBITDA, EV/EBIT, EV/Sales, P/B, P/TBV, EV/FCF, PEG
	•	sector: P/NAV, P/FFO, EV/ARR, EV/EBITDAR
—
3.4
Asset-based methods
—
	•	adjusted net assets (ANCC, ANR)
	•	liquidation value (orderly, forced)
	•	replacement value
	•	SOTP
	•	holding NAV
	•	mixed methods and goodwill (goodwill annuity, UEC)
—
3.5
« Investor » and value methods
—
	•	Buffett method (owner earnings, margin of safety)
	•	Graham formula and Graham Number √(22.5 × EPS × BVPS)
	•	net-net (NCAV)
	•	Greenwald Earnings Power Value
	•	Magic Formula
	•	Shiller CAPE
	•	Tobin’s Q
	•	Lynch value (PEG)
	•	reverse DCF (implied expectations, Mauboussin)
—
3.6
Private companies and private equity
—
	•	LBO (sources and uses, cash sweep, IRR and MOIC, entry/exit sensitivity)
	•	VC method
	•	First Chicago
	•	PWERM
	•	OPM for share classes
	•	build-up
	•	waterfall and cap table
	•	pre-revenue heuristics: Berkus, scorecard, risk factor summation
Pre-revenue heuristics are labeled heuristics, not valuation.
3.7
Sector-specific
—
	•	Banks: DDM and excess return, P/TBV vs ROTE
	•	Insurance: embedded value
	•	Real estate: NAV and cap rate
	•	Oil & gas: PV-10 of reserves
	•	Mining: NPV per asset
	•	Pharma / biotech: rNPV (probability of success by phase)
	•	Cyclicals: mid-cycle normalization
—
3.8
Mergers and acquisitions
—
	•	synergy value and integration costs
	•	EPS accretion / dilution
	•	exchange ratio
	•	contribution analysis
	•	break-even synergies
	•	PPA / goodwill
—
3.9
Capital structure and dilutive securities
	•	diluted share count (treasury stock method, if-converted)
	•	market value of debt
	•	Merton model (bridge F5 / F19)
	•	distressed value (reorganization value, DCF with default probability)
—
3.10
Synthesis
—
	•	football field
	•	weighted triangulation
	•	value ranges (Monte Carlo, F12)
	•	tornado (F19)
A range rather than a single point.
F3 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F3-P01
Critical
3.2
FCFF DCF for a bank or insurer
Debt is an operating input; FCFF ill-defined
DDM or excess return (3.7)
F3-P02
Critical
3.2
Terminal value with g ≥ WACC or g > potential nominal growth
Infinite value; economy absorbed
Refuse; g ≤ F15.11 bound
F3-P03
Critical
3.2
Terminal value > 75-80% of EV with no alert
The result is the terminal assumption
Mandatory warning; show TV share and implied multiples
F3-P04
High
3.2
WACC with book weights or historical cost of debt
Market values and target structure are needed
Market values; target; iterate or APV
F3-P05
High
3.2
Nominal / real or currency inconsistency between flows and rate
Real flows discounted at a nominal rate
Check currency × nominal/real × periodicity
F3-P06
High
3.2
DCF without predictable flows or with durably negative FCF
Value dominated by TV
VC, rNPV, real options (F12.12)
F3-P07
High
3.2
Terminal ROIC > WACC forever
Eternal competitive advantage is indefensible
ROIC fade toward WACC; RONIC = WACC in base case
F3-P08
Medium
3.2
Mid-year convention forgotten or misapplied to TV
Bias of about (1+WACC)^0.5
Parameterized convention; reference test
F3-P09
High
3.1
Beta from a single noisy regression
Wide standard error; illiquid stocks
Unlevered sector beta; Blume / Vasicek; Dimson (F4.1)
F3-P10
High
3.1
Historical risk premium from a single window or double-counted country premium
Window-dependent; country risk already in flows
Implied premium; document source and window
F3-P11
Medium
3.1
Risk-free rate with different currency or maturity than flows
Inconsistency
Same currency and comparable duration
F3-P12
Medium
3.1
Size premium applied without stability test
Unstable effect
Optional; stability test
F3-P13
Critical
3.3
P/E with negative or near-zero earnings
Meaningless ratio
Refuse; EV/Sales, EV/EBITDA or DCF
F3-P14
High
3.3
EV/EBITDA across companies with different standards or capital intensity
IFRS 16, capex, D&A
Normalize; EV/EBIT or EV/(EBITDA − capex)
F3-P15
High
3.3
PEG with negative or unsustainable growth
Inconsistent value
Refuse; normalized growth
F3-P16
High
3.3
Multiple average dominated by outliers
Small sample
Median or trimmed; at least 5 comparables; show dispersion
F3-P17
High
3.3
Mixing LTM and NTM multiples, non-calendarized years
Time mismatch
Calendarize; period consistency
F3-P18
Medium
3.3
Control premium and illiquidity discount stacked mechanically
Overlap
Justify; no automatic stacking
F3-P19
High
3.4
Adjusted net assets for a services company with intangible value
Book assets ≠ value
Goodwill or DCF; asset value as a floor only
F3-P20
High
3.5
Graham Number for a company with few tangible assets
Formula built on tangible assets
Refuse; EPV or DCF
F3-P21
Medium
3.5
CAPE or Tobin’s Q as a timing signal
Regime indicators, unreliable short term
Label as context indicator
F3-P22
High
3.5
Margin of safety on a fragile intrinsic value
False precision
Range; reverse DCF
F3-P23
High
3.6
Pre-revenue heuristics presented as valuation
No quantitative foundation
Label « heuristic »
F3-P24
High
3.6
LBO with identical entry and exit multiples and maximum leverage
Cosmetic IRR
Exit multiple sensitivity; sustainable leverage test (DSCR)
F3-P25
Medium
3.7
rNPV with generic probabilities of success
PoS depends on phase and indication
Source by phase and indication
F3-P26
High
3.8
Synergies without integration costs or timing
Value creation overstated
Net discounted synergies with ramp-up
F3-P27
Medium
3.9
Undiluted share count despite in-the-money options or convertibles
Value per share overstated
Treasury stock method; if-converted
F3-P28
Medium
3.10
Ad hoc weighted average hiding the gap between methods
False consensus
Show the range and the gap; documented weights
F3 · Testable hypotheses and checks
	•	predictable cash flows
	•	stable or modeled capital structure
	•	g < r
	•	truly comparable peers
	•	homogeneous accounting standards
	•	nominal / real and currency consistency
F3 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Company valuation (central engine)
Selects, according to the profile (listed or not, financial or industrial, positive or negative flows, cyclical or not), a set of methods (DCF + multiples + asset-based or Buffett); computes the gaps; flags discarded methods and why; returns a range
F1, F2, F9.3, F10, F11, F12.9, F15.11, F19.11
F3 · Ownership rules and notes
	•	CAPM owned by F9; beta owned by F10.6 / F11; WACC owned by F3 (called by F2 and F5).
	•	Merton owned by F5.7; called by F3.9 and F19.
Family 4 — Equities and Stock Markets
F4 · Identity card
Item
Content
Role
Return, risk, factors, signals, microstructure, indices, options (uses), events, positioning, ETFs. No recommendation: structured results only.
Calls (upstream)
F1.5 (returns), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (multiple-testing corrections), F10.6 (regression), F11.4 (GARCH, EWMA), F11.6 (cointegration), F19 (drawdown)
Called by (downstream)
F6, F7, F8 (OHLC volatility), F9 (liquidity), F19 (market impact)
Owner of
	•	OHLC volatility estimators (4.1)
	•	Market impact and microstructure (4.7)
	•	Technical signals (4.6)
	•	Event studies (4.10)
	•	Style factors (4.5)
Content
12 sub-domains · 22 pitfalls (4 critical) · 1 N3 engine(s)
F4 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
4.1
Adjusted returns, risk and prices
	•	split and dividend adjustment
	•	price vs total returns
	•	volatility: close-to-close, Parkinson, Garman-Klass, Rogers-Satchell, Yang-Zhang (EWMA: F11.4; GARCH: F11)
	•	drawdown (owned by F19)
	•	beta: OLS, Dimson (illiquid stocks), rolling
	•	Jensen’s alpha, tracking error, information ratio (owned by F9.6)
—
OHLC estimators stay here; F6, F7, F8 reuse them.
4.2
Corporate actions
	•	TERP and theoretical value of subscription right
	•	spin-off
	•	share buybacks
	•	diluted share count
—
—
4.3
Dividends and shareholder yield
	•	yield
	•	payout
	•	dividend cover
	•	growth
	•	total shareholder yield (dividends + buybacks + deleveraging)
« dividend aristocrats » screening
—
4.4
Market valuation and regime indicators
	•	earnings yield
	•	CAPE
	•	Tobin’s Q
	•	Buffett indicator (market cap / GDP)
	•	implied risk premium
	•	yield gap
—
Split: computing a multiple belongs to F2 / F3; its market-level interpretation is here.
4.5
Factors and styles
	•	quantile sorting
	•	long-short portfolios
	•	multifactor regression
	•	style analysis (Sharpe)
	•	Fama-French 3 / 5, Carhart
	•	value, size, 12-1 momentum
	•	quality (profitability, Novy-Marx)
	•	low volatility / BAB
	•	investment (CMA)
	•	liquidity (Amihud, Pastor-Stambaugh)
Stability tests and transaction costs are mandatory.
4.6
Technical and quantitative signals
SMA, EMA, MACD, RSI, stochastic, Bollinger, ATR, ADX, OBV, VWAP, Donchian, Ichimoku
	•	time-series and cross-sectional momentum
	•	mean reversion (z-score, Ornstein-Uhlenbeck)
	•	breakout
	•	pairs and cointegration (F11.6)
Backtest protocol mandatory (look-ahead, survivorship, costs, data snooping: White reality check, Deflated Sharpe). Result labeled « signal, not evidence ».
4.7
Microstructure and liquidity
	•	quoted, effective, realized spread
	•	Amihud
	•	Roll estimator
	•	ADV
	•	days to liquidate
	•	free float
	•	turnover
	•	market impact model (square root, Almgren-Chriss)
	•	implementation shortfall
	•	TWAP / VWAP execution cost
Position size bound; links F9 and F19.
4.8
Indices and market
	•	index construction (cap-weighted, float, equal-weighted, price-weighted, fundamental)
	•	rebalancing
	•	TR / NR / PR versions
	•	concentration (HHI, top-10 weight)
	•	market breadth (advance/decline, % above 200-day MA)
	•	VIX-type methodology (model-free implied variance)
—
—
4.9
Equity options (uses)
	•	volatility surface (SVI)
	•	smile and skew
	•	term structure
	•	variance risk premium
	•	put/call ratio
	•	strategy payoffs: covered call, protective put, collar, straddle, spreads, condor
—
Pricing is in F1.7.
4.10
Event studies
—
	•	abnormal returns (market model), CAR, significance tests
	•	earnings surprise (SUE) and PEAD
	•	IPO (underpricing)
	•	index inclusion
—
4.11
Positioning
	•	short interest
	•	days-to-cover
	•	borrow fees
	•	insider transactions
	•	institutional ownership
—
—
4.12
ETFs and funds
	•	premium / discount to NAV
	•	tracking difference and tracking error
	•	TER
	•	effect of replication
—
—
F4 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F4-P01
Critical
4.1
Prices not adjusted for splits and dividends
Wrong returns (a 2:1 split shows −50%)
Adjusted prices; check against corporate actions
F4-P02
High
4.1
OHLC estimators (Parkinson, Garman-Klass) with large opening gaps
Assume a continuous process: volatility understated
Yang-Zhang or gap correction
F4-P03
High
4.1
OLS beta on illiquid stocks
Asynchronous trading: downward bias
Dimson or Scholes-Williams
F4-P04
Medium
4.1
√252 annualization on weekly or monthly data
Wrong factor
Data frequency explicit in the input
F4-P05
High
4.4
Fed model or Buffett indicator as a timing signal
Unstable relations, very few cycles
Label « context indicator »
F4-P06
Critical
4.5
Published factors taken for granted
Post-publication decay, data mining
Stability tests, costs, Deflated Sharpe, t > 3 threshold (F10.5)
F4-P07
High
4.5
Long-short without borrow or transaction costs
Illusory gross alpha
Costs from 4.7 and borrow fees from 4.11
F4-P08
Medium
4.5
12-1 momentum without excluding the last month
Short-term reversal
Systematic skip-month
F4-P09
Critical
4.6
Backtest without look-ahead and survivorship control
Unrealistic results
Point-in-time data; historical universe including delisted names
F4-P10
Critical
4.6
Trying many indicators or parameters without correction
Near-certain false positives (data snooping)
White RC, SPA, Deflated Sharpe, PBO (F10.5)
F4-P11
High
4.6
Parameter optimization on the full sample
Overfitting
Walk-forward; purged k-fold (F10.6)
F4-P12
High
4.6
Mean-reversion z-score on a non-stationary series
No real mean reversion
F11.2 tests; OU half-life; rolling cointegration test (F11.6)
F4-P13
Medium
4.6
Standard technical parameters without justification
Arbitrary choice
Parameter sensitivity study
F4-P14
High
4.7
Quoted spread taken as execution cost
Ignores size and impact
Impact model; implementation shortfall
F4-P15
High
4.7
Average liquidity (ADV, Amihud) used for stress sizing
Stress liquidity is far lower
Liquidity stress (F19.6)
F4-P16
Medium
4.8
TR / NR / PR versions confused
Performance differences (dividends, taxes)
Index version in the input
F4-P17
High
4.9
Skew read without correcting for dividends and financing
Wrong forward
Implied forward (F1.7)
F4-P18
High
4.10
Overlapping event windows
Contaminated abnormal returns
Clean windows; robust standard errors
F4-P19
Medium
4.10
Market model estimated on a window containing the event
Bias
Prior estimation window
F4-P20
Medium
4.11
Short interest published with a lag taken as real time
Look-ahead
Publication date, not reference date
F4-P21
High
4.12
Tracking difference confused with tracking error
Distinct concepts
Both, with definitions
F4-P22
High
4.12
ETF premium / discount measured with an unsynchronized NAV
Artificial premium (underlying markets closed)
Indicative intraday NAV; timestamps
F4 · Testable hypotheses and checks
	•	stationarity of returns
	•	heteroskedasticity
	•	autocorrelation (momentum)
	•	sufficient liquidity
	•	no survivorship bias
F4 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Security profile
Brings together valuation, factors, risk, liquidity and signals; produces no recommendation
F3, F4.5, F4.7, F11.4, F19
F4 · Ownership rules and notes
	•	Jensen’s alpha, tracking error, information ratio and Sharpe are owned by F9.6.
	•	Drawdown is owned by F19.
	•	Backtest: one of the three validation protocols to harmonize (F4.6, F12.13, F19.4).
Family 5 — Bonds and Credit
F5 · Identity card
Item
Content
Role
Bond pricing and rate sensitivity, curves, interest-rate models, spreads, default and loss models, issuer analysis, money markets, bond portfolios.
Calls (upstream)
F1 (discounting, interpolation), F2 (ratios), F10.2 (copulas), F13.11 (survival), F15 / F17 (r*, public debt), F20 (calibration)
Called by (downstream)
F3 (cost of debt, Merton), F9, F16.4 (IRRBB), F19 (credit, Merton)
Owner of
	•	Bond pricing, duration, convexity
	•	Yield curves and interest-rate models
	•	Merton and default models
	•	Credit spreads
	•	IFRS 9 ECL / CECL
Content
10 sub-domains · 24 pitfalls (2 critical) · 3 N3 engine(s)
F5 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
5.1
Pricing and yield
	•	clean price and accrued coupon (ICMA / ISDA)
	•	YTM (solver)
	•	current yield
	•	yield to call, put, worst
	•	money-market yield and discount yield (T-bills)
	•	zero-coupon
	•	FRN (discount margin)
	•	inflation-linked bonds (real yield, breakeven, index ratio, deflation floor)
	•	amortizing
	•	perpetual
	•	step-up
	•	convertibles (bond floor, parity, premium, binomial)
—
5.2
Rate sensitivity
	•	Macaulay and modified duration
	•	effective duration
	•	key rate durations
	•	DV01 / PV01
	•	convexity
	•	duration + convexity approximation
	•	spread duration
	•	immunization (Redington, Fong-Vasicek M²)
	•	cash-flow matching
	•	bullet / barbell / ladder strategies
—
5.3
Yield curve
	•	forwards
	•	slopes (2s10s, 5s30s)
	•	butterfly
	•	steepening / flattening indicators
	•	bootstrapping (bonds, swaps)
	•	Nelson-Siegel, Svensson
	•	splines (cubic, smoothing)
	•	Smith-Wilson (Solvency II, UFR)
	•	OIS / €STR / SOFR curves and multi-curve discounting
	•	term premium (ACM)
	•	r* (HLW, shared with F15 / F17)
Checks: decreasing discount factors, positive forwards (outside negative-rate regimes), repricing errors of input instruments.
5.4
Interest-rate models
—
	•	Vasicek, CIR, Hull-White, Ho-Lee, BDT, Black-Karasinski
	•	HJM, LMM
	•	SABR (volatility)
	•	Black-76 and Bachelier for caps, floors, swaptions
—
5.5
Embedded options and structured credit
—
	•	rate tree and OAS (callables, putables)
	•	MBS (CPR, SMM, PSA, WAL)
	•	ABS and CLO (waterfalls): later phase
—
5.6
Spreads and credit market
	•	G-spread, I-spread, Z-spread, ASW, OAS
	•	CDS spread
	•	CDS-bond basis
	•	CS01
	•	risk-neutral default probability and default intensity (reduced form)
	•	recovery
	•	jump-to-default
Rule: spread ≈ default intensity × (1 − recovery). Risk-neutral is not read as a historical probability (λ ratio).
5.7
Default and loss models
	•	expected loss PD × LGD × EAD
	•	unexpected loss
	•	LGD
	•	recovery rate by seniority
	•	structural (Merton, KMV and distance to default, Black-Cox, Leland)
	•	intensity-based (Jarrow-Turnbull, Duffie-Singleton)
	•	scoring (logit / probit)
	•	transition matrices (annualization, generators)
	•	point-in-time vs through-the-cycle PD
	•	portfolio: Vasicek ASRF, CreditMetrics, CreditRisk+, Gaussian copula, Basel IRB formula
	•	IFRS 9 ECL (stages 1/2/3, 12-month vs lifetime), CECL
Gaussian copula: limitations documented since 2008.
5.8
Issuer analysis
—
	•	corporate (coverage, leverage, FFO / debt, covenants, agency-style scorecards)
	•	sovereign (debt dynamics, DSA, fiscal space; F15, F17, F18)
	•	muni (tax-equivalent yield)
Debt dynamics are owned by F17.6.
5.9
Short rates and money markets
	•	repo
	•	OIS
	•	FRA
	•	rate futures with convexity adjustment
	•	implied policy-rate path (F17)
—
—
5.10
Bond portfolios
—
	•	return decomposition (carry, roll-down, rate change, spread change)
	•	horizon total return
	•	attribution (Campisi)
	•	tracking error
	•	stratified sampling indexation
	•	LDI
	•	duration hedge ratio
—
F5 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F5-P01
High
5.1
YTM alone to compare securities with embedded options or non-standard flows
Rate-contingent cash flows
OAS; yield-to-worst
F5-P02
High
5.1
Accrued coupon with the wrong convention (ICMA vs ISDA)
Wrong dirty price
Security’s convention in the input
F5-P03
Medium
5.1
YTM read as realized return
Assumes reinvestment at the YTM
Horizon total return (5.10)
F5-P04
High
5.1
Inflation breakeven read as a pure forecast
Contains risk and liquidity premia
Label; decompose
F5-P05
High
5.2
Modified duration for embedded options
Cash flows depend on rates
Effective duration
F5-P06
High
5.2
Duration + convexity approximation for large shocks
Error grows
Full repricing
F5-P07
High
5.2
Portfolio duration with only parallel shifts
Ignores slope moves
Key rate durations
F5-P08
Medium
5.2
Immunization not rebalanced
Duration drifts
Rebalancing; convexity test
F5-P09
Critical
5.3
Curve with non-decreasing discount factors or unjustified negative forwards
Implied arbitrage
Mandatory checks; repricing of input instruments
F5-P10
High
5.3
Single curve to discount and project
Post-crisis: multi-curve
OIS curve to discount, dedicated projection curve
F5-P11
Medium
5.3
Nelson-Siegel without constraints or multi-start
Unstable parameters
Constraints; multi-start (F20.4)
F5-P12
High
5.4
CIR or lognormal models in negative-rate regimes
Imposed positivity
Normal or shifted model
F5-P13
High
5.4
Calibrating on historical prices rather than on options
Inconsistent with the market
Calibration on caps and swaptions
F5-P14
Medium
5.4
Multi-factor model calibrated on few instruments
Over-parameterization
Regularization; identifiability (F20.4)
F5-P15
High
5.5
OAS with fixed prepayment
CPR depends on rates
Rate-linked prepayment model
F5-P16
High
5.6
CDS spread read as a real default probability
Risk-neutral ≠ historical
λ ratio; label « risk-neutral PD »
F5-P17
Medium
5.6
CDS-bond basis without funding and liquidity costs
Non-arbitrageable gap
Decompose
F5-P18
Critical
5.7
Gaussian copula without tail-dependence test
Underestimates simultaneous defaults (2008)
Alternative copulas; sensitivity (F10.2)
F5-P19
High
5.7
Annualized transition matrices without checking the generator
Non-embeddable matrix
Generator check; stability
F5-P20
High
5.7
Point-in-time PD confused with through-the-cycle
Regulatory and management uses differ
Mandatory label
F5-P21
Medium
5.7
IFRS 9: staging criteria (SICR) misapplied
Mis-calibrated provisions
Documented criteria
F5-P22
High
5.8
Debt dynamics with a market rate instead of the average effective rate
Wrong measure
Implicit effective rate (F17.6)
F5-P23
High
5.9
Rate futures without convexity adjustment
Forward bias
Mandatory adjustment
F5-P24
Medium
5.10
Attribution without separating carry and roll-down
Misleading reading
Decomposition 5.10
F5 · Testable hypotheses and checks
	•	no arbitrage on the curve
	•	YTM solver convergence
	•	stability of transition matrices
	•	quote quality (liquidity, bid / ask)
F5 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Curve and interest-rate risk analysis
Curve construction, forwards, slopes, duration, convexity, shock scenarios
F1.6, F5.2, F5.3, F20.4
Issuer credit analysis
F2 ratios, market spread, structural and reduced-form PD, comparison with rating
F2, F5.6, F5.7, F5.8
Bond portfolio risk
Return decomposition, DV01 / CS01, tracking error, attribution
F5.2, F5.10, F19
F5 · Ownership rules and notes
	•	Merton owned by F5; called by F3.9 and F19.
	•	Survival analysis (default hazard) owned by F13.11.
	•	Public debt dynamics owned by F17.6.
Family 6 — Cryptocurrencies and Digital Assets
F6 · Identity card
Item
Content
Role
Taxonomy, data, tokenomics, on-chain and protocol valuation, DeFi (AMM, lending, perpetuals), crypto derivatives, specific risk, indicators, tax. Protocol parameters and the regulatory framework change fast: always dated and versioned.
Calls (upstream)
F4.1 (OHLC vol), F4.7 (impact), F1.7 (options), F7.2 (carry), F10.2 (EVT), F19
Called by (downstream)
F16.9 (stablecoins, CBDC)
Owner of
	•	Tokenomics (6.3)
	•	On-chain valuation (6.4)
	•	AMM, impermanent loss, health factor (6.6)
	•	Stablecoins (6.6)
Content
10 sub-domains · 24 pitfalls (4 critical) · 2 N3 engine(s)
F6 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
6.1
Taxonomy and data
	•	classification (currency, L1 / L2 platform, governance, stablecoin, LST / LRT, tokenized RWA, NFT)
	•	multi-venue price aggregation (VWAP, wash-trading filtering)
	•	on-chain / off-chain data separation, CEX / DEX
—
Conventions to fix: 24/7 market, UTC timestamps, 365-day annualization, price source choice.
6.2
Return and risk
	•	log returns
	•	volatility (F4.1, 365 basis)
	•	drawdown (F19)
	•	rolling correlation with equities, gold, dollar
	•	dominance
	•	beta vs BTC
—
Fat tails, regime breaks, short histories.
6.3
Supply and tokenomics
	•	circulating, total, maximum supply
	•	market cap vs FDV
	•	inflation rate
	•	issuance schedule (Bitcoin halving every 210,000 blocks)
	•	burn (EIP-1559 type)
	•	staking ratio
	•	vesting and unlocks (upcoming dilution)
	•	velocity
	•	concentration (Gini, Nakamoto coefficient, top holders)
real staking yield = nominal yield − issuance dilution
—
6.4
On-chain valuation (Bitcoin and long-history assets)
	•	realized cap and realized price
	•	MVRV and MVRV Z-score
	•	NUPL
	•	SOPR
	•	Puell Multiple
	•	Mayer Multiple
	•	miner production cost (hashrate, difficulty, efficiency, energy price)
	•	Hash Ribbons
—
Stock-to-Flow and rainbow charts: heuristics. These indicators are regime indicators, not valuations.
6.5
Protocol valuation
	•	fees, revenues (before and after incentives)
	•	P/F, P/S
	•	TVL
	•	MC/TVL
	•	NVT, NVM
	•	Metcalfe or Metcalfe-like
	•	DCF of flows accruing to token holders (only with real fee switch, buybacks or distribution)
	•	equation of exchange (Burniske)
	•	discount rate by comparison with staking yield
—
6.6
DeFi: AMM, lending, perpetuals, stablecoins
	•	AMM: constant product x·y = k, price impact and slippage, impermanent loss IL = 2√r/(1+r) − 1 (r = price ratio), Uniswap v3-style concentrated liquidity (capital efficiency, range, time out of range)
	•	Lending: utilization rate, kinked rate model, health factor = Σ(collateral × liquidation threshold) / debt, liquidation price, liquidation bonus
	•	Perpetuals: funding rate, mark / index basis, open interest, liquidation price by leverage and margin mode
	•	Yield: APR vs APY, breakdown fees / emissions / leverage
	•	LP P&L (fees − IL)
	•	LVR (loss-versus-rebalancing)
	•	gas cost, MEV (sandwich) as execution cost
	•	liquidation cascade simulation
	•	stablecoins: peg gap, collateralization ratio, reserve composition, depeg probability (indicator, not a predictive model)
Owner of stablecoins; F16.9 calls them.
6.7
Crypto derivatives
	•	annualized futures basis
	•	cash-and-carry
	•	annualized funding
	•	DVOL-type implied vol index
	•	inverse (coin-settled) option pricing
	•	cash-and-carry with costs (margin, financing, venue risk)
Base pricing in F1.7.
6.8
Specific risk
—
semi-quantitative grids (to be labeled as such): counterparty (proof of reserves, concentration), smart contract (audits, age, historical TVL), bridge and oracle, custody, governance (vote concentration), regulatory, liquidity (book depth, slippage for a given size)
Links: F4.7 (impact), F19 (overall risk).
6.9
Market indicators
	•	net flows to / from exchanges
	•	stablecoin supply ratio (SSR)
	•	ETF flows
	•	aggregate funding
	•	liquidations
	•	breadth
	•	correlation with risk assets
—
—
6.10
Accounting and tax
	•	acquisition cost FIFO, LIFO, weighted average cost, global portfolio value method (French variant)
	•	realized and unrealized gains
—
Module parameterized by jurisdiction, never hard-coded.
F6 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F6-P01
Critical
6.1
Price from a single illiquid venue; reported volumes without filtering
Wash trading, manipulation
Multi-venue aggregation, VWAP, filtering
F6-P02
High
6.1
√252 annualization
Market open 24/7
√365
F6-P03
High
6.2
Gaussian VaR on crypto
Fat tails
ES and EVT (F10.2, F19)
F6-P04
High
6.2
Short histories (most tokens < 5 years) and regime breaks
Unstable estimates
INSUFFICIENT_DATA; wide intervals
F6-P05
High
6.2
Crypto / equity correlation assumed stable
Regime dependent
Rolling correlation + stress
F6-P06
High
6.3
Comparing FDVs across tokens with different unlock schedules
Future dilution not homogeneous
Normalize by unlocks
F6-P07
Medium
6.3
Market cap read literally
Lost or locked supply
Effective supply
F6-P08
High
6.3
Nominal staking yield without deducting issuance
Real yield is lower
Real yield = nominal − dilution
F6-P09
Critical
6.4
Stock-to-Flow used for a numerical forecast
Regression of non-stationary series (spurious)
Heuristic; forbidden for forecasting
F6-P10
High
6.4
On-chain indicators presented as valuation
Regime indicators
Labeling
F6-P11
High
6.4
MVRV, NUPL applied to assets without long history
Insufficient cycles
Reserved for long-history assets
F6-P12
Critical
6.5
Classic P/E or DCF without flows attributed to the token
No claim on the flows
Require real fee switch, buybacks or distribution
F6-P13
High
6.5
MC/TVL across chains with different economic models
Not comparable
Compare within a category
F6-P14
High
6.5
TVL with double counting
Overstatement
Double-counting correction
F6-P15
High
6.5
Revenues before incentives
Revenues subsidized by issuance
Revenue net of incentives
F6-P16
High
6.6
Impermanent loss ignored in an LP’s APY
Yield overstated
LP P&L = fees − IL (LVR)
F6-P17
High
6.6
APR presented as APY
Compounding omitted
Explicit compounding frequency
F6-P18
Critical
6.6
Health factor without oracle-gap scenario or cascade
Immediate liquidation
Cascade simulation; buffers
F6-P19
High
6.6
Depeg probability quantified like a model
Indicator, not a predictive model
Label « indicator »
F6-P20
High
6.6
Frozen regulatory status of stablecoins and ETFs
Moving framework (MiCA: transition ended on 1 July 2026; GENIUS Act: implementing rules in progress)
Dated jurisdiction parameter; recheck at each fiche
F6-P21
High
6.7
Standard Black-Scholes for inverse options or coin-margined contracts
Non-linear payoff in margin currency
Adaptation (F1.7)
F6-P22
Medium
6.7
Cash-and-carry without margin, financing and venue-risk costs
Net yield overstated
Full costs
F6-P23
High
6.8
Risk grids presented as quantitative scores
Semi-quantitative
Mandatory labeling
F6-P24
High
6.10
Hard-coded tax regime
Varies by jurisdiction
Parameterized, versioned module
F6 · Testable hypotheses and checks
	•	no dominant wash trading
	•	local stationarity
	•	sufficient history (most tokens < 5 years)
	•	consistency across data sources
F6 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Digital asset profile
Supply, valuation, risk, liquidity
F6.1–6.5, F4.7, F19
DeFi position analysis
Leverage, liquidation, impermanent loss, contract risk
F6.6, F6.8, F19
F6 · Ownership rules and notes
	•	Stablecoins: owner F6.6; F16.9 calls them.
	•	OHLC volatility: owner F4.1; F6 uses the 365 basis.
Family 7 — Commodities
F7 · Identity card
Item
Content
Role
Contracts, forward curve and carry, price models, supply-demand fundamentals, metals, energy, agriculture, hedging, positioning. Non-storable goods (electricity) and physical delivery (quality, location) require specific rules.
Calls (upstream)
F1.7 (options), F4.1 (OHLC vol), F4.6 (backtest protocol), F5 (real rates), F8 (currencies), F11 (cointegration), F12.9 (Monte Carlo, LSM), F13.2 (elasticities), F18 (terms of trade)
Called by (downstream)
F6.7 (crypto basis), F8.2 (CIP), F19
Owner of
	•	Forward curve and cost of carry (7.2)
	•	Back-adjusted continuous contract
	•	Minimum-variance hedge ratio (7.10)
	•	Energy and agricultural spreads
Content
12 sub-domains · 21 pitfalls (2 critical) · 2 N3 engine(s)
F7 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
7.1
Structure and contracts
	•	contract specifications (unit, size, quality, delivery location, maturities)
	•	spot vs futures vs physical
	•	expiry calendar
	•	roll rules
—
—
7.2
Forward curve and cost of carry
	•	F = S·e^((r + u − y)T) (u: storage, y: convenience yield)
	•	implied convenience yield
	•	basis
	•	contango / backwardation
	•	roll yield
	•	calendar spreads
continuous contract construction: back-adjusted (Panama) or ratio-adjusted, depending on use
—
7.3
Returns and indices
—
	•	total return decomposition = spot + roll yield + collateral (Gorton-Rouwenhorst)
	•	index construction (weighting, roll schedule, ER vs TR)
—
7.4
Price models
—
	•	one-factor Schwartz (mean reversion)
	•	Gibson-Schwartz (spot + convenience yield)
	•	Schwartz-Smith (short / long term)
	•	seasonal models
	•	jumps for electricity
	•	Samuelson effect
	•	Hotelling rule
	•	options: Black-76, Asian, spread (Margrabe, Kirk), storage and swing (LSM, F12.9)
—
7.5
Supply-demand fundamentals
	•	stock-to-use
	•	days of cover
	•	stock z-score vs 5-year mean
	•	utilization rate
	•	marginal cost curve and breakeven price
	•	WASDE-type balance sheet
	•	price elasticities of supply and demand (F13)
	•	crop yield models (weather, growing degree days)
	•	stocks → curve structure relation (Working, Fama-French 1987)
—
7.6
Precious metals
	•	gold/silver and platinum/palladium ratios
	•	link to real rates (F5), dollar (F8), lease rates
regression of gold on real rates and dollar, with mandatory stability test (F11)
Relationship breakdown observed in recent years.
7.7
Energy
	•	crack spread (3-2-1)
	•	spark spread = electricity − gas × heat rate
	•	dark spread
	•	Brent-WTI spread
	•	netback
	•	refining margin
	•	HDD / CDD
	•	gas storage fill rate
	•	LCOE (discounting F1) and LCOS
	•	merit order
	•	load duration curve
	•	renewables capture price
	•	carbon price and fuel-switching threshold
—
7.8
Agriculture
	•	crush spread (soybean)
	•	ethanol margin
	•	local basis (cash − futures)
	•	cost of production
	•	livestock ratios
	•	crop condition indices
	•	seasonality
effect of price policies (support, quotas, export restrictions)
—
7.9
Industrial metals
	•	smelter TC / RC
	•	C1 and AISC costs
	•	cash-3M spread
	•	LME / SHFE stocks
	•	physical premia
	•	Chinese demand proxies
	•	copper / gold ratio (heuristic)
—
7.10
Hedging
	•	minimum-variance hedge ratio h* = ρ·σ_S/σ_F
	•	hedge effectiveness (R²)
	•	basis risk
	•	cross-hedging
	•	rolling hedge
	•	layered programs
	•	collars
	•	swaps
	•	hedge accounting (IFRS 9 effectiveness)
	•	margin call management
—
7.11
Positioning and factors
COT (open interest, managed money positions, z-scores)
carry factors (term structure), momentum, value (5-year reversal), basis-momentum (Boons-Prado)
F4.6 protocol and F10.5 corrections apply.
7.12
Macro and logistics
	•	sensitivity to inflation surprises
	•	commodity currencies (F8)
	•	terms of trade (F18)
	•	Baltic Dry Index
	•	geographic arbitrage windows
	•	quality differentials
—
—
F7 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F7-P01
Critical
7.2
Unadjusted continuous contract used for a backtest
Roll jumps become fake returns
Back-adjusted or ratio-adjusted
F7-P02
High
7.2
Carry relation applied to electricity
Non-storable: no carry arbitrage
Expectations and seasonality models
F7-P03
High
7.2
Contango or backwardation read as a spot forecast
The term structure is not a forecast
Roll yield as a return component
F7-P04
High
7.2
Roll on an illiquid or near-expiry maturity
Unreliable prices, delivery risk
Roll rule on the liquid contract
F7-P05
High
7.3
Spot return confused with the total return of an index
Roll yield and collateral omitted
Gorton-Rouwenhorst decomposition
F7-P06
High
7.4
Pure GBM for a strongly mean-reverting commodity
Variance diverges
Schwartz / OU
F7-P07
High
7.4
Constant volatility across the curve
Samuelson effect: vol rises toward expiry
Volatility term structure
F7-P08
Medium
7.4
Storage or swing options valued by simple averages
Option value poorly captured
LSM (F12.9)
F7-P09
High
7.5
Stock-to-use compared across sources with different definitions
Heterogeneous
Source definition in the input
F7-P10
High
7.6
Gold / real-rate relationship assumed stable
Recent breakdown
Mandatory stability test (F11.8)
F7-P11
Medium
7.6
Gold/silver ratios as a value signal
Heuristic
Label
F7-P12
High
7.7
Crack spread without quality or location adjustment
Biased refining margin
Netback; adjustments
F7-P13
High
7.7
LCOE compared across technologies without system cost or intermittency
Bias in favor of variable sources
Capture price; LCOS
F7-P14
High
7.7
Spark spread with a single heat rate
Varies by plant
Plant-specific heat rate
F7-P15
Medium
7.9
Copper / gold ratio as a reliable macro indicator
Heuristic
Label
F7-P16
Critical
7.10
Stack-and-roll without a liquidity plan (Metallgesellschaft case)
Massive margin calls
Liquidity plan; layered program
F7-P17
High
7.10
Ratio h* estimated on price levels
Spurious regression (non-stationarity)
Returns or ECM (F11.6)
F7-P18
Medium
7.10
Hedge accounting: poorly documented effectiveness
Hedge not eligible
Documented IFRS 9 effectiveness test
F7-P19
High
7.11
Commodity factors without a backtest protocol
Data snooping
F4.6 + F10.5
F7-P20
Medium
7.11
COT used at reference date rather than publication date
Look-ahead
Publication date
F7-P21
Medium
7.12
Baltic Dry Index read as a global trade indicator
Specific to dry bulk
Context
F7 · Testable hypotheses and checks
	•	stationarity of spreads (cointegration, F11)
	•	seasonality
	•	storability
	•	liquidity of distant maturities
F7 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Commodity market analysis
Curve, fundamentals, positioning, marginal-cost valuation
F7.2, F7.5, F7.11, F11, F13.2
Physical exposure hedging
Hedge ratio, basis risk, margin call liquidity, hedge accounting
F7.10, F8.7, F19.6
F7 · Ownership rules and notes
	•	Longstaff-Schwartz: owner F12.9; F7.4 calls it.
	•	Forward curve and carry: owner F7.2; called by F6.7 and F8.2.
Family 8 — Currencies and Forex
F8 · Identity card
Item
Content
Role
Quotation conventions, forwards and basis, equilibrium value, return and risk, strategies, FX options, hedging, macro and currency crises, microstructure.
Calls (upstream)
F1.5 (returns), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (carry), F13.2, F14.9 (PPP), F15, F18
Called by (downstream)
F17.8, F18.10, F19, F9 (portfolio hedging)
Owner of
	•	FX conventions and fixings
	•	CIP and basis
	•	Garman-Kohlhagen and FX vol surface
	•	Currency hedge ratios
Content
9 sub-domains · 19 pitfalls (1 critical) · 2 N3 engine(s)
F8 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
8.1
Conventions
	•	pairs, base / quote, pips
	•	cross rates and triangulation
	•	bid / ask
	•	value date (T+2, exceptions such as USD/CAD)
	•	fixings (WM/Refinitiv, ECB)
	•	onshore / NDF distinction
—
Every converted rate carries its source and timestamp.
8.2
Forwards and basis
	•	covered interest parity (CIP)
	•	forward points
	•	FX swap
	•	NDF
	•	annualized forward premium / discount
cross-currency swap and basis (CIP deviation since 2008)
—
8.3
Equilibrium value
	•	absolute and relative PPP (EKS, Geary-Khamis: owned by F14.9)
	•	NEER and REER (trade weights, CPI or unit labor cost deflators)
	•	real rate differential
	•	BEER, FEER
	•	monetary model
	•	Dornbusch (overshooting)
	•	Balassa-Samuelson
	•	fair-value regressions (current account, NIIP, terms of trade)
PPP converges slowly (half-life 3 to 5 years, Rogoff puzzle). Uncovered interest parity (UIP) is empirically rejected: never a forecast.
8.4
Return and risk
	•	return in base currency (F1.5)
	•	realized and implied volatility
	•	carry-to-vol
	•	factors (dollar, carry: Lustig-Roussanov-Verdelhan)
	•	safe-haven behavior
—
—
8.5
Strategies
—
	•	carry
	•	momentum
	•	value (REER)
Bid/ask and roll costs mandatory; carry crash risk (negative skew) to document; F4.6 protocol.
8.6
FX options
	•	Garman-Kohlhagen
	•	delta conventions (spot, forward, premium-adjusted)
	•	delta-neutral ATM
	•	volatility quoting (ATM, 25Δ risk reversal, 25Δ butterfly, market vs smile strangle)
	•	surface construction (vanna-volga, SABR)
	•	barriers (knock-in/out, one-touch, double-no-touch)
	•	quanto
—
8.7
Hedging
	•	transaction, translation, economic exposure
	•	minimum-variance hedge ratio
	•	hedging cost (rate differential + basis)
	•	hedged return decomposition = local return + forward premium
	•	optimal hedge ratio for an international portfolio (asset-currency correlation)
	•	layered hedging
	•	netting
	•	IFRS 9 effectiveness
Hedging is never « free ».
8.8
Macro and currency crises
	•	reserve adequacy (IMF ARA metric, Greenspan-Guidotti rule)
	•	pass-through to inflation (F15)
	•	Marshall-Lerner conditions and J-curve (owned by F13.2)
	•	exchange-rate regime classification (Reinhart-Rogoff)
	•	exchange market pressure index (Girton-Roper)
	•	early-warning signals (Kaminsky-Reinhart)
	•	forward-implied devaluation probability
	•	Mundell trilemma
—
8.9
Microstructure and execution
	•	effective spread
	•	order flow (Evans-Lyons)
	•	fixing impact
	•	triangular arbitrage detection
—
Link F4.7 for execution.
F8 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F8-P01
High
8.1
Direct / indirect quote confused (base vs quote)
Inverted value
Pair convention in the input
F8-P02
High
8.1
Fixing, spot and mid not distinguished; time zones
Price gaps
Source and timestamp
F8-P03
Medium
8.1
T+1 / T+2 value date depending on the pair
Wrong forwards and interest
Calendar by pair
F8-P04
High
8.2
CIP as an exact equality without basis
Persistent gap since 2008
Include the basis
F8-P05
Critical
8.3
UIP used as a forecast
Empirically rejected (forward premium puzzle, Fama regression)
Forbidden as a forecast
F8-P06
High
8.3
PPP as a short-term signal
Half-life 3 to 5 years
Long horizon only
F8-P07
High
8.3
REER with unsuitable weights or deflators
Distorted equilibrium value
Documented choice; sensitivity
F8-P08
High
8.4
Currency return added to local return
Cross term
Compounding (F1.5)
F8-P09
High
8.5
Carry without crash-risk measurement
Apparent return, negative skew
Tail measures; drawdown
F8-P10
High
8.5
FX strategies without bid/ask or roll
Illusory gross alpha
Mandatory costs
F8-P11
High
8.6
Flat-volatility Black-Scholes for barriers
The smile changes the price
Vanna-volga or local / stochastic vol models
F8-P12
High
8.6
Spot / forward / premium-adjusted delta confused
Wrong ATM strikes
Explicit convention
F8-P13
Medium
8.6
Market strangle vs smile strangle confused
Wrong surface
Explicit convention
F8-P14
High
8.7
Systematic 100% hedge without examining asset-currency correlation
Can increase risk
Optimal ratio
F8-P15
High
8.7
Hedging cost assumed zero
Rate differential + basis
Explicit cost
F8-P16
Medium
8.7
Dynamic hedging without rebalancing costs
Costs omitted
Include
F8-P17
High
8.8
ARA metric applied without considering the exchange-rate regime
Calibrated by regime
Regime in the input
F8-P18
High
8.8
Pressure index read as a crisis probability
Indicator only
Label
F8-P19
Medium
8.9
Order flow on unrepresentative data
Sample bias
Document the source
F8 · Testable hypotheses and checks
	•	convertibility
	•	stability of macro relations
	•	prevailing exchange-rate regime
	•	pair liquidity
	•	time-zone consistency
F8 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Currency pair analysis
Equilibrium value, carry, positioning, volatility
F8.2–8.5, F13.2, F14.9
Currency risk of a portfolio or company
Exposure, hedging, cost
F8.7, F9, F18.10, F19
F8 · Ownership rules and notes
	•	Marshall-Lerner: owner F13.2; F8.8 calls it.
	•	PPP: owner F14.9; F8.3 calls it.
Family 9 — Portfolio and Asset Allocation
F9 · Identity card
Item
Content
Role
Portfolio measurement, input estimation, modern theory and alternatives, strategic and tactical allocation, performance and attribution, rebalancing, dependence, sizing, total wealth, private assets.
Calls (upstream)
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utility), F19 (drawdown, CVaR), F20 (solvers)
Called by (downstream)
F3 (CAPM), F4, F6, F8, F19 (contributions)
Owner of
	•	CAPM, SML, CML
	•	Sharpe, Treynor, Jensen’s alpha, information ratio, tracking error (9.6)
	•	Variance contributions
	•	Portfolio optimization formulations
	•	Performance attribution
Content
11 sub-domains · 28 pitfalls (2 critical) · 3 N3 engine(s)
F9 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
9.1
Portfolio measurement
	•	return and variance
	•	risk contributions (marginal, by component, in %)
	•	diversification ratio
	•	effective number of bets (entropy, Meucci)
	•	HHI
	•	beta
	•	rebalancing bonus ≈ ½(Σ wᵢσᵢ² − σₚ²)
—
F9.1 keeps variance contributions; F19.5 adds VaR / ES by Euler.
9.2
Input estimation
covariance: sample, shrinkage (Ledoit-Wolf, OAS), factor models, random-matrix-theory denoising (Marchenko-Pastur), EWMA and DCC (F11), robust estimators
expected returns: equilibrium via reverse optimization, building-block (current yield + growth + valuation change), factor premia, CMA-type market assumptions, Black-Litterman
Checks: conditioning, positive semi-definiteness (Higham), N assets / T observations ratio.
9.3
Modern theory
—
	•	Markowitz (frontier, minimum variance, tangency)
	•	Tobin separation
	•	CML, SML
	•	CAPM (tool owned here)
	•	constraints (long-only, bounds, turnover, cardinality, sectors)
—
9.4
Alternative optimization methods
—
	•	Black-Litterman (views, Idzorek confidence)
	•	resampled efficiency (Michaud)
	•	robust optimization
	•	minimum variance
	•	maximum diversification (Choueifaty)
	•	risk parity / ERC
	•	risk budgeting
	•	HRP, HERC, NCO (López de Prado)
	•	mean-CVaR (Rockafellar-Uryasev)
	•	min-CDaR
	•	1/N (mandatory benchmark, DeMiguel et al.)
	•	inverse volatility
	•	volatility targeting
	•	Kelly criterion (fractional)
	•	Merton problem w* = (μ − r)/(γσ²)
	•	tracking-error-constrained optimization (enhanced indexing)
Rule: an engine always compares at least one structural method (1/N, risk parity) with an optimization method.
9.5
Strategic, tactical, dynamic allocation
—
	•	SAA by objective-horizon-constraint profile (IPS)
	•	TAA with tactical risk budget
	•	glide path
	•	CPPI and TIPP
	•	buy-and-hold / constant-mix / convex
	•	core-satellite
	•	60/40
	•	LDI (funding ratio, surplus)
	•	ALM for pensions and insurance
	•	goal-based investing (success probability via F12)
	•	decumulation: 4% rule (Bengen), Guyton-Klinger, variable withdrawal (VPW), sequence risk
Results are probabilities, not guarantees.
9.6
Performance and attribution
Sharpe, Sortino, Treynor, Jensen’s alpha, information ratio, Calmar, Omega, M², tracking error, active share, up/down capture
	•	reliable Sharpe: autocorrelation correction (Lo 2002), Probabilistic Sharpe, equality test (Jobson-Korkie / Memmel), minimum history length
	•	attribution: Brinson-Hood-Beebower, Brinson-Fachler, multi-period linking (Carino, Menchero, GRAP, Frongello), currency attribution (Karnosky-Singer), factor attribution (style analysis, holdings)
Check: the sum of effects must equal excess return. Deflated Sharpe in F10.5.
9.7
Rebalancing and costs
—
	•	calendar, threshold, optimal (Leland, Donohue-Yip)
	•	tax-aware
	•	cost model (linear, quadratic, impact)
	•	tax-loss harvesting (rules to parameterize)
	•	asset location by tax wrapper
—
9.8
Diversification and dependence
	•	conditional and stress correlations
	•	tail dependence
	•	absorption ratio (Kritzman)
	•	sign changes of the equity-bond correlation
—
—
9.9
Risk management and sizing
	•	risk budgeting
	•	volatility targeting
	•	position sizing (Kelly, fixed-fractional, vol-target)
	•	concentration limits
	•	liquidity caps (F4.7)
	•	drift of daily-leveraged ETFs (volatility drag)
	•	cost-benefit of tail hedging
	•	parameterizable regulatory constraints (UCITS 5/10/40 rule, to verify)
	•	ESG indicators (WACI, exclusions)
—
—
9.10
Total wealth (individuals)
—
	•	human capital (present value of future income)
	•	asset-liability matching of wealth
	•	liquidity need
Distinguish tolerance (psychometric), capacity (financial) and need (objective); the most binding one bounds the allocation.
9.11
Private and alternative assets
—
	•	return desmoothing (Geltner, Getmansky-Lo-Makarov)
	•	TVPI / DPI / RVPI
	•	PME (Kaplan-Schoar, Long-Nickels)
	•	commitment pacing (Takahashi-Alexander)
	•	liquidity budget
	•	J-curve
—
F9 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F9-P01
Critical
9.2
Historical mean returns as raw optimization input
The optimizer amplifies estimation error
Black-Litterman, equilibrium, shrinkage, robust optimization
F9-P02
Critical
9.2
Sample covariance when N is close to T
Near-singular matrix, extreme weights
Shrinkage, RMT; N/T ratio check
F9-P03
High
9.2
Matrix not positive semi-definite
Invalid optimizer input
Higham correction
F9-P04
High
9.3
Mean-variance without constraints or robustification
Concentrated, unstable portfolios
Constraints; resampling
F9-P05
High
9.3
Mean-variance on non-linear payoffs or heavy tails
Variance does not capture the risk
Mean-CVaR
F9-P06
Medium
9.3
CAPM taken for empirical truth
Low explanatory power
Context; multifactor models
F9-P07
High
9.4
No comparison with 1/N
Optimizers are often beaten out of sample
1/N mandatory
F9-P08
High
9.4
Black-Litterman with views but no consistent confidence
Views dominate
Confidence (Idzorek); sensitivity to views
F9-P09
High
9.4
Full Kelly
Extreme drawdowns, estimation error
Fractional Kelly
F9-P10
High
9.4
Levered risk parity without financing cost or rate risk
Performance overstated
Explicit leverage cost
F9-P11
Medium
9.4
HRP / NCO without clustering stability test
Unstable trees
Sensitivity study
F9-P12
High
9.5
4% rule as a guarantee
Depends on sequence, horizon, country
Monte Carlo probabilities
F9-P13
High
9.5
Retirement projection with i.i.d. normal returns
Underestimates tails and sequences
Block bootstrap; regimes
F9-P14
Medium
9.5
CPPI without gap risk
Multiplier too high
Gap test
F9-P15
High
9.6
Annualized Sharpe of smoothed or autocorrelated strategies
Overstated (Lo 2002)
Correction; Probabilistic Sharpe
F9-P16
High
9.6
Comparing two Sharpe ratios without a test
Non-significant difference
Jobson-Korkie / Memmel
F9-P17
Medium
9.6
Sortino / Omega with unspecified threshold
Not comparable
MAR in the input
F9-P18
High
9.6
Multi-period attribution without linking
Non-additive effects
Carino, Menchero; sum check
F9-P19
High
9.6
Unsuitable benchmark
Misleading attribution
Documented benchmark
F9-P20
High
9.7
Rebalancing without costs or taxes
Gross alpha
Cost model
F9-P21
Medium
9.7
Tax-loss harvesting outside local rules
Non-compliant
Jurisdiction parameters
F9-P22
High
9.8
Average historical correlation as a crisis diversification guarantee
Correlations rise under stress
Stress correlations, tail dependence
F9-P23
High
9.8
Equity-bond correlation assumed negative
Sign changes with the inflation regime
Conditional correlation
F9-P24
High
9.9
Daily-leveraged ETFs held long term
Volatility drag
Drift simulation
F9-P25
Medium
9.9
5/10/40 rule applied without checking the version
To be verified at source
Versioned parameters
F9-P26
High
9.10
Tolerance, capacity and need confused
Unsuitable allocation
Three measures; the most binding bounds
F9-P27
High
9.11
Raw volatility of private equity or unlisted real estate
Artificially low (smoothing)
Desmoothing
F9-P28
Medium
9.11
TVPI / IRR compared with listed indices without PME
Not comparable
PME (Kaplan-Schoar)
F9 · Testable hypotheses and checks
	•	covariance stability (sub-period test)
	•	N/T
	•	normality or tails
	•	no smoothed returns
	•	sufficient liquidity to implement the allocation
F9 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Portfolio construction
Several optimizers, comparison and sensitivity, gaps exposed
F9.2–9.4, F10.8, F11.4, F20
Existing portfolio analysis
Risk, performance, attribution, diversification
F9.1, F9.6, F9.8, F19
Retirement or goal planning
Monte Carlo, success probability
F9.5, F12.9, F12.10
F9 · Ownership rules and notes
	•	CAPM: owner F9.3; called by F3 and F4.
	•	Utility (CRRA, CARA): owner F13.3; called by F9.
	•	Internal duplicate to settle: Black-Litterman appears in 9.2 and 9.4.
Family 10 — Statistics and Probability
F10 · Identity card
Item
Content
Role
I.i.d. and cross-sectional data, general toolbox. F10 hosts the registry of precondition tests that feeds step 3 of routing: the choice of a method never relies on a test hand-written in each family. Temporal dependence belongs to F11.
Calls (upstream)
F11 (stationarity), F20 (convexity, solvers)
Called by (downstream)
All families (precondition registry); F3, F4, F7, F8 (regression, beta); F5, F19, F9.8 (copulas, EVT); F4.6, F7.11, F8.5, F9 (multiple-testing corrections)
Owner of
	•	Registry of precondition tests (10.4)
	•	Copulas and extreme value theory (10.2)
	•	Multiple-testing corrections, Deflated Sharpe, PBO (10.5)
	•	Regression and beta (10.6)
	•	Data quality and point-in-time (10.10)
Content
12 sub-domains · 40 pitfalls (8 critical) · 3 N3 engine(s)
F10 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
10.1
Descriptive statistics
	•	mean, median, trimmed and winsorized means
	•	variance, MAD, IQR
	•	skewness, excess kurtosis
	•	quantiles (Hyndman-Fan convention to be fixed)
	•	classic and robust z-score
	•	binning (Freedman-Diaconis), KDE
	•	rolling and expanding statistics without look-ahead
	•	correlations: Pearson, Spearman, Kendall, distance correlation, partial correlation
—
—
10.2
Probability and distributions
	•	normal, lognormal, Student-t and skewed t, Laplace, stable, GED, NIG, variance-gamma, Poisson, binomial, exponential, Weibull, Gamma, Beta, Pareto, GPD, GEV, mixtures
	•	PDF, CDF, quantile, characteristic function
	•	Bayes, conditional expectation, inequalities (Markov, Chebyshev, Jensen)
	•	ruin probability
	•	Markov chains
	•	Poisson and Hawkes processes
	•	copulas (owned here; used by F5 and F19): Gaussian, Student, Clayton, Gumbel, Frank, vines, tail-dependence coefficients
	•	extreme value theory (owned here): block maxima, POT / GPD, Hill estimator, mean excess plot
The central limit theorem is misleading when variance is infinite or nearly so.
10.3
Estimation and intervals
—
	•	maximum likelihood, method of moments, GMM, EM
	•	robust estimators (Huber, MCD)
	•	shrinkage (James-Stein, Ledoit-Wolf)
	•	delta method
	•	intervals: Wald, profile likelihood, BCa bootstrap, Wilson and Clopper-Pearson, HAC standard errors (Newey-West), cluster-robust
	•	block bootstrap, stationary bootstrap (Politis-Romano)
—
10.4
Hypothesis tests
	•	mean, variance, proportions, independence: t (Student, Welch, paired), z, F, χ², ANOVA, Kruskal-Wallis, Mann-Whitney, Wilcoxon, Levene, Bartlett
	•	normality: Jarque-Bera, Shapiro-Wilk, Anderson-Darling, Kolmogorov-Smirnov (Lilliefors), D’Agostino
	•	series and forecasting: Ljung-Box, Durbin-Watson, Breusch-Godfrey, Lo-MacKinlay variance ratio, BDS, Diebold-Mariano, permutation tests, LR / Wald / LM
	•	test selection rule (deterministic tree): variable type → number of groups → pairing → normality and size → selected test, non-parametric fallback
	•	reporting with effect size, power and sample size
Precondition registry feeding step 3 of routing.
10.5
Multiple comparisons and anti-overfitting
—
	•	Bonferroni, Holm, Šidák
	•	Benjamini-Hochberg and Yekutieli (FDR)
	•	Romano-Wolf
	•	White Reality Check, Hansen SPA
	•	Model Confidence Set
	•	Deflated Sharpe Ratio
	•	Probability of Backtest Overfitting (CSCV)
	•	t > 3 threshold for new factors (Harvey-Liu-Zhu)
Mandatory for any signal, factor or strategy resulting from exploration (F4.6, F7.11, F8.5, F9).
10.6
Regression and causal inference
—
	•	linear: OLS and Gauss-Markov, adjusted R², VIF, diagnostics (Breusch-Pagan, White, RESET, Cook, leverage), HC0-HC3 robust errors, WLS, GLS, Ridge, Lasso, Elastic Net, PCR / PLS, quantile regression, robust regressions (Huber, Theil-Sen)
	•	non-linear and panel: logit, probit, GLM, GAM, splines, Fama-MacBeth, fixed and random effects (Hausman)
	•	causality: instrumental variables (2SLS, Stock-Yogo, Sargan / Hansen), difference-in-differences, regression discontinuity, propensity score
	•	validation: AIC / BIC, cross-validation, purged k-fold with embargo, walk-forward
Links F13 and F17 for policy evaluation.
10.7
Bayesian inference
—
	•	conjugates (Beta-binomial, Normal-Normal)
	•	MCMC (Metropolis-Hastings, Gibbs, HMC / NUTS)
	•	credible intervals
	•	Bayes factor
	•	hierarchical models
	•	empirical Bayes
Checks: R-hat, effective sample size, prior sensitivity. Links F9 (Black-Litterman), F11 (BVAR).
10.8
Multivariate analysis
	•	Cholesky, SVD, eigenvalues, conditioning
	•	nearest positive semi-definite matrix (Higham)
	•	PCA (Kaiser, scree, parallel analysis, Marchenko-Pastur)
	•	factor analysis, ICA
	•	clustering (k-means, hierarchical, DBSCAN, GMM)
	•	Mahalanobis distance
	•	anomaly detection (LOF, Isolation Forest, MCD)
	•	correlation graphs (Mantegna MST, distance √(2(1−ρ)))
—
10.9
Supervised learning (scope to be validated)
—
	•	trees, random forest, gradient boosting, SVM, k-NN, neural networks, regularization
	•	metrics: MSE, MAE, MASE, out-of-sample R² (Campbell-Thompson), precision / recall, F1, AUC, Gini / KS, Brier, log-loss, calibration (Platt, isotonic)
	•	interpretability: SHAP (Shapley in F13.6), permutation importance
Naive baseline mandatory, purged CV, leakage control.
10.10
Data quality
	•	outliers (robust z, IQR, Hampel, Grubbs)
	•	winsorization
	•	missing data (MCAR / MAR / MNAR, imputation, MICE)
	•	transformations (log, Box-Cox, Yeo-Johnson, rank)
	•	rebasing
	•	frequency alignment
	•	point-in-time vs revised data
—
Never fill silently: every treatment goes into checks and warnings. Survivorship, look-ahead, selection and publication biases are standard checks.
10.11
Reproducibility
	•	seed and generator management (PCG64)
	•	logging of versions and parameters
	•	random variate generation (inversion, Box-Muller, acceptance-rejection)
—
Monte Carlo and variance reduction in F12.9.
10.12
Applied probability and information
	•	probability of reaching a threshold (first passage under GBM)
	•	distribution of compounded return by horizon
	•	entropy, Kullback-Leibler divergence, mutual information, Wasserstein distance
	•	PSI (model drift)
	•	Hurst exponent
	•	Benford’s law (screening, F2.9)
	•	power-law exponent by maximum likelihood (Clauset et al.)
—
—
F10 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F10-P01
High
10.1
Pearson on a non-linear relationship or with outliers
Linear measure, sensitive to extremes
Spearman, Kendall, distance correlation
F10-P02
Medium
10.1
Mean alone on an asymmetric distribution
Not representative
Median, quantiles
F10-P03
High
10.1
Quantile convention not specified
Results differ from one tool to another
Hyndman-Fan convention fixed in the trace
F10-P04
Critical
10.1
Z-scores or rolling statistics computed on the whole sample
Look-ahead
Causal expanding or rolling windows
F10-P05
High
10.2
CLT invoked with infinite or near-infinite variance
Very slow convergence
Stable laws; bootstrap; EVT
F10-P06
High
10.2
Hill estimator with poorly chosen threshold
Bias
Mean excess plot; threshold stability
F10-P07
Medium
10.2
Gaussian copula by habit
No tail dependence
Compare by criterion and test
F10-P08
High
10.3
Wald for proportions near 0 or 1
Poor coverage
Wilson, Clopper-Pearson
F10-P09
Critical
10.3
I.i.d. bootstrap on dependent series
Destroys dependence
Block or stationary bootstrap
F10-P10
High
10.3
Non-robust standard errors (autocorrelation, heteroskedasticity)
Invalid tests
HAC, cluster-robust
F10-P11
Medium
10.3
HAC with arbitrary truncation
Biased standard errors
Documented truncation rule
F10-P12
High
10.4
p-value alone
Significant ≠ important
Effect size + power
F10-P13
High
10.4
Parametric test on small non-normal samples
Invalid
Selection tree; non-parametric fallback
F10-P14
Medium
10.4
Normality test on very large samples
Rejects almost always
QQ-plot; effect size
F10-P15
Medium
10.4
Diebold-Mariano in small samples without correction
Distorted test size
Harvey-Leybourne-Newbold correction
F10-P16
Critical
10.5
No correction for multiple comparisons
False positives
Holm, BH, Deflated Sharpe
F10-P17
High
10.5
t = 2 threshold for new factors
Too lax
t > 3 (Harvey-Liu-Zhu)
F10-P18
High
10.5
Deflated Sharpe without counting trials performed
Number of tests underestimated
Trial log (number of trials)
F10-P19
Critical
10.6
OLS on non-stationary series
Spurious regression
F11.2 tests; cointegration or differences
F10-P20
Critical
10.6
Correlation interpreted as causation
Omitted variables, reverse causality
Explicit identification strategy
F10-P21
High
10.6
Stepwise without out-of-sample validation
Overfitting
Purged cross-validation
F10-P22
High
10.6
Weak instruments judged by F > 10 alone
Rule of thumb insufficient for inference
Stock-Yogo, robust tests (Anderson-Rubin)
F10-P23
High
10.6
Random cross-validation on financial series
Information leakage
Purged k-fold + embargo; walk-forward
F10-P24
Medium
10.6
Coefficients interpreted individually despite multicollinearity
High VIF
VIF; Ridge; variable groups
F10-P25
High
10.7
MCMC without convergence diagnostics
Unrepresentative sample
R-hat, ESS
F10-P26
Medium
10.7
Informative prior unjustified and untested
Result = prior
Prior sensitivity
F10-P27
High
10.8
PCA on non-standardized variables
Dominated by scale
Standardize
F10-P28
Medium
10.8
Arbitrary number of components
Noise retained
Parallel analysis, Marchenko-Pastur
F10-P29
High
10.9
Complex model on a small noisy financial sample without baseline
Overfitting
Mandatory baseline; purged CV
F10-P30
Critical
10.9
Data leakage (future features, global normalization)
Unrealistic performance
Causal pipeline
F10-P31
Medium
10.9
AUC on highly imbalanced classes
Misleading
PR-AUC; calibration
F10-P32
Critical
10.10
Silent filling of missing values
Invisible bias
Log; refuse or degrade explicitly
F10-P33
High
10.10
Missing value treated as zero
Distortion
Distinguish NA and 0
F10-P34
Critical
10.10
Revised data used to simulate the past
Look-ahead
Point-in-time, vintages
F10-P35
High
10.10
Survivorship bias (current universe)
Artificial outperformance
Historical universe including delisted names
F10-P36
Medium
10.10
Winsorization on the entire sample
Look-ahead
Causal thresholds
F10-P37
High
10.11
Stochastic results without seed or version
Not reproducible
Seed, version, parameters logged
F10-P38
Medium
10.12
Hurst on small samples without correction
Strong bias
Bias correction
F10-P39
High
10.12
Power law estimated by log-log OLS
Biased estimator
MLE (Clauset et al.)
F10-P40
High
10.12
Benford as proof
Screening only
Label
F10 · Testable hypotheses and checks
	•	independence
	•	normality
	•	homoskedasticity
	•	sample size
	•	no selection bias (F10 is where these tests are defined once)
F10 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Statistical diagnostic of a dataset
Quality, distribution, outliers, tests; referral to F11 for stationarity
F10.1, F10.4, F10.10, F11.2
Anti-overfitting validation of a signal or model
Purged CV, multiple corrections, Deflated Sharpe, PBO
F10.5, F10.6, F9.6
Guided test
Automatic choice of the right test given the data, with justification
F10.4
F10 · Ownership rules and notes
	•	Copulas and EVT: owner F10.2 (application in F19).
	•	Diebold-Mariano test: F10.4. Clark-West, Giacomini-White, encompassing: F11.10. Model Confidence Set: F10.5.
	•	Regression and beta: owner F10.6 / F11.
	•	Shapley value: owner F13.6; called by SHAP (F10.9).
Family 11 — Econometrics and Time Series
F11 · Identity card
Item
Content
Role
Handles temporal dependence. F11 estimates and diagnoses, F12 forecasts. Opens the series qualification pipeline (11.14), which feeds the routing of F4, F7, F8, F12 and F15.
Calls (upstream)
F10 (tests, bootstrap, HAC, regression)
Called by (downstream)
F4.6, F7, F8, F9.2 (DCC), F12, F15 (output gap, r*, NAIRU), F5.3, F17, F19
Owner of
	•	Series qualification pipeline (11.14)
	•	GARCH, DCC, HAR, EWMA (11.4)
	•	Cointegration, ECM, ARDL (11.6)
	•	Kalman, HP filter (11.7)
	•	Regimes and breaks (11.8)
	•	Time-series model evaluation (11.10)
Content
14 sub-domains · 34 pitfalls (3 critical) · 3 N3 engine(s)
F11 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
11.1
Series preparation
	•	transformations (log, difference, seasonal difference)
	•	decomposition (classical, STL, X-13ARIMA-SEATS)
	•	trading-day adjustment
	•	calendar alignment
	•	temporal disaggregation (Chow-Lin, Denton)
	•	series outlier detection (additive, level shift, Chen-Liu)
	•	vintage management (real-time vs revised data, F10.10)
—
11.2
Stationarity and unit roots
	•	ADF, Phillips-Perron, KPSS, DF-GLS (Elliott-Rothenberg-Stock), Zivot-Andrews, Lee-Strazicich (breaks)
	•	panel unit roots (LLC, IPS, Maddala-Wu)
	•	joint ADF + KPSS reading (2×2 matrix: stationary, unit root, ambiguous, suspected breaks)
	•	choice of deterministic terms (Dolado et al. strategy)
A single test never concludes.
11.3
Univariate models
—
	•	AR, MA, ARMA, ARIMA, SARIMA, ARIMAX
	•	transfer functions, intervention analysis
	•	ARFIMA (long memory, GPH estimator)
	•	Box-Jenkins method (ACF / PACF), AIC / BIC / HQ
Checks: roots outside the unit circle, invertibility, residuals (Ljung-Box, ARCH-LM, normality), no over-differencing.
11.4
Volatility
	•	EWMA (RiskMetrics)
	•	realized variance, bipower variation, realized kernel (microstructure noise)
	•	univariate: ARCH, GARCH(1,1), EGARCH, GJR, APARCH, IGARCH, GARCH-M, FIGARCH, conditional laws (t, skew-t, GED), HAR-RV (Corsi), GARCH-MIDAS, stochastic volatility
	•	multivariate: CCC, DCC (Engle), BEKK, O-GARCH, realized covariance
Checks: α + β < 1 (unless IGARCH is intended), half-life = ln(0.5)/ln(α + β), no residual ARCH, VaR backtest (F19).
11.5
Stationary multivariate models
—
	•	VAR(p) (order, root stability)
	•	Granger and Toda-Yamamoto causality
	•	IRF, FEVD, historical decomposition
	•	structural identification: Cholesky, long-run restrictions (Blanchard-Quah), sign restrictions (Uhlig, Rubio-Ramírez-Waggoner-Zha), proxy-SVAR, high-frequency, narrative
	•	BVAR (Minnesota prior, Giannone-Lenza-Primiceri), FAVAR, dynamic factor models, TVP-VAR, threshold and regime VAR, GVAR, panel VAR
	•	local projections (Jordà)
—
11.6
Cointegration and error correction
—
	•	Engle-Granger, Phillips-Ouliaris
	•	Johansen (trace, maximum eigenvalue, deterministic case)
	•	ARDL bounds test (Pesaran-Shin-Smith)
	•	VECM, weak exogeneity, β restrictions
	•	Gregory-Hansen (break)
	•	threshold cointegration (TAR, M-TAR)
	•	pairs: hedge ratio (OLS, TLS, Kalman), spread, z-score, Ornstein-Uhlenbeck, half-life
Cointegration is unstable out of sample: rolling test mandatory (F4.6).
11.7
State space, filters and cycles
—
	•	Kalman filter and smoother
	•	unobserved components (local level, local trend, Harvey structural)
	•	dynamic beta
	•	HP filter (λ = 1,600 quarterly, 6.25 annual, 129,600 monthly; Ravn-Uhlig correction)
	•	Baxter-King, Christiano-Fitzgerald, Beveridge-Nelson
	•	Hamilton filter (2018)
Shared engine: output gap, r* (Holston-Laubach-Williams), time-varying NAIRU (called from F15, F5, F17).
11.8
Regimes and breaks
—
	•	Markov-switching (Hamilton)
	•	TAR, SETAR, STAR
	•	HMM on assets
	•	breaks: Chow, CUSUM, CUSUM-SQ, Quandt-Andrews (sup-F), Bai-Perron, Hansen
	•	online detection: CUSUM, Page-Hinkley, Bayesian change-point (Adams-MacKay)
Expected regime duration = 1/(1 − p_ii). Smoothed probabilities forbidden in real time. Number of regimes by BIC and out-of-sample validation.
11.9
Panel and policy evaluation
—
	•	dynamic panel (Arellano-Bond, Blundell-Bond, Nickell bias, Sargan, AR(2))
	•	panel cointegration (Pedroni, Kao, Westerlund)
	•	Pesaran CCE
	•	Driscoll-Kraay errors
	•	modern difference-in-differences (Callaway-Sant’Anna, Sun-Abraham, Goodman-Bacon decomposition), event study, synthetic control
—
11.10
Evaluation of time-series models
—
	•	pseudo out-of-sample forecasts (rolling vs expanding window)
	•	Clark-West (nested models)
	•	Giacomini-White
	•	encompassing
	•	Mincer-Zarnowitz
	•	density scores (log-score, PIT)
DM in F10.4, MCS in F10.5.
11.11
Mixed frequencies and real time
—
	•	MIDAS (Almon, Beta), U-MIDAS
	•	mixed-frequency VAR
	•	dynamic factor models (Giannone-Reichlin-Small)
	•	bridge equations
	•	ragged edge and release calendar
The nowcasting engine is in F12.
11.12
Financial econometrics
—
	•	predictive regressions (Stambaugh bias, IVX)
	•	overlapping observations (Hodrick, Newey-West)
	•	term-structure regressions (Campbell-Shiller, Cochrane-Piazzesi)
	•	asynchronous correlations (Hayashi-Yoshida, Epps effect)
Out-of-sample R² expected to be very low (Goyal-Welch).
11.13
Frequency-domain analysis (scope to be validated)
	•	periodogram
	•	spectrum
	•	coherence
	•	wavelets
	•	band-pass filters
—
—
11.14
Series qualification pipeline (selection rule of F11)
—
	•	1. frequency, calendar, vintage
	•	2. seasonality and trading days
	•	3. breaks and outliers
	•	4. order of integration (ADF + KPSS, with breaks)
	•	5. autocorrelation (Ljung-Box) and long memory
	•	6. heteroskedasticity (ARCH-LM)
	•	7. recommended model class, with discarded models and reasons
—
F11 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F11-P01
Critical
11.1
Revised series used to assess what a model would have forecast
Look-ahead
Vintages, real-time data
F11-P02
High
11.1
Seasonal adjustment on the whole sample
Revised seasonal factors: look-ahead
Recursive seasonal adjustment
F11-P03
High
11.2
Concluding from a single unit-root test
Low power of ADF near the unit root
Joint ADF + KPSS reading
F11-P04
High
11.2
Untreated breaks
Bias toward not rejecting the unit root
Zivot-Andrews, Lee-Strazicich
F11-P05
High
11.2
Wrong choice of deterministic terms
Invalid test
Dolado et al. strategy
F11-P06
High
11.3
ARIMA on a series with unmodeled break
Distorted parameters
Treat breaks
F11-P07
High
11.3
ARMA on a heteroskedastic series without a volatility model
Invalid inference
Add a model from 11.4
F11-P08
Medium
11.3
Over-differencing
Non-invertible MA
Invertibility check
F11-P09
High
11.4
GARCH on a short sample (of the order of < 500 observations, threshold to be sourced)
Unstable estimation
INSUFFICIENT_DATA; EWMA fallback
F11-P10
High
11.4
GARCH without treating breaks
Artificial persistence
Test breaks (11.8)
F11-P11
High
11.4
Full BEKK when N is large
Over-parameterization
DCC; factor models
F11-P12
High
11.4
α + β ≥ 1 ignored
Non-stationary variance
Check; IGARCH if intended
F11-P13
High
11.5
Dense VAR when the number of parameters approaches T
Overfitting
BVAR or FAVAR
F11-P14
High
11.5
Granger read as structural causality
Predictive causality only
Label
F11-P15
High
11.5
Cholesky identification without examining ordering
Results depend on ordering
Robustness to orderings
F11-P16
Medium
11.5
IRF without confidence bands
False precision
Bootstrap or Bayesian
F11-P17
Critical
11.6
Regression in levels without cointegration test
Spurious regression
F11.2 then F11.6 tests
F11-P18
High
11.6
Engle-Granger beyond two variables
Single vector; asymmetry in choice of dependent variable
Johansen
F11-P19
High
11.6
Cointegration assumed stable out of sample
Frequent breaks
Rolling test (F4.6)
F11-P20
Medium
11.6
Johansen deterministic case poorly chosen
Invalid tests
Documented choice
F11-P21
High
11.7
Real-time HP without flagging end-of-sample bias
Unstable output gap
Uncertainty band
F11-P22
High
11.7
HP treated as a model of the trend
Hamilton critique
Hamilton filter as alternative
F11-P23
Medium
11.7
λ not adapted to frequency
Inadequate smoothing
1,600 / 6.25 / 129,600
F11-P24
Critical
11.8
Smoothed Markov-switching probabilities in real time
They use the future
Filtered probabilities only
F11-P25
High
11.8
Number of regimes chosen without validation
Over-segmentation
BIC; out of sample
F11-P26
Medium
11.8
Chow test with a break date chosen after the fact
Biased test
Quandt-Andrews, Bai-Perron
F11-P27
High
11.9
Two-way fixed effects with staggered treatment and heterogeneous effects
Negative weights, bias
Callaway-Sant’Anna, Sun-Abraham
F11-P28
High
11.9
Instrument proliferation in panel GMM
Overfitting
Limit instruments; Sargan / Hansen
F11-P29
High
11.10
Diebold-Mariano on nested models
Non-normal statistic
Clark-West
F11-P30
Medium
11.10
Evaluation on a single window
Unstable
Rolling-origin
F11-P31
High
11.11
Ragged edge ignored
Nowcast bias
Release calendar handled
F11-P32
High
11.12
Long-horizon regression with overlapping observations without correction
Invalid inference
Hodrick, Newey-West
F11-P33
High
11.12
Predictive regression without Stambaugh bias correction
Persistent regressor
IVX or correction
F11-P34
Medium
11.13
Spectrum computed on non-stationary series
Spectral leakage
Detrending; window
F11 · Testable hypotheses and checks
	•	stationarity
	•	no breaks
	•	white-noise residuals
	•	parameter stability
	•	exogeneity
	•	no omitted non-stationary variables
F11 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Time-series diagnostic
Qualification pipeline 11.14
F11.1–11.8, F10.4
Two-series relationship analysis
Correlation vs cointegration vs Granger, with automatic choice of OLS / ECM / ARDL / VAR
F11.2, F11.5, F11.6, F10.6
Regime and break detection
Markov-switching, break tests; only filtered probabilities in real time
F11.8
F11 · Ownership rules and notes
	•	HP filter: owner F11.7; called by F15.3 and F15.10 (credit-to-GDP gap, one-sided version).
	•	r*, NAIRU, output gap: owners F15.3 / F15.5; F11.7 provides the engine.
	•	EWMA: owner F11.4; called by F4.1 and F19.3 (duplicate to settle).
Family 12 — Forecasting and Simulation
F12 · Identity card
Item
Content
Role
F11 estimates and diagnoses; F12 produces forecasts and simulated paths, and evaluates them. No forecast without a baseline and an uncertainty measure; every forecast is archived immutably.
Calls (upstream)
F10, F11, F13, F15
Called by (downstream)
All families (baselines, metrics); F3.10, F7.4, F9.5, F19, F20.7
Owner of
	•	Forecasting framework, baselines, metrics (12.1, 12.6)
	•	Monte Carlo and Longstaff-Schwartz (12.9)
	•	Economic scenario generators (12.10)
	•	Global sensitivity (12.11)
	•	Real options and decisions (12.12)
Content
13 sub-domains · 27 pitfalls (3 critical) · 4 N3 engine(s)
F12 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
12.1
Forecasting framework
—
	•	output type (point, interval, density, scenario)
	•	horizon
	•	loss function (symmetric, asymmetric, LINEX, pinball)
	•	direct vs iterative forecasting
	•	mandatory baselines (naive, seasonal naive, drift, random walk)
No forecast without a baseline and uncertainty. Immutable forecast log.
12.2
Smoothing and statistical methods
—
	•	moving averages
	•	simple exponential smoothing, Holt, Holt-Winters
	•	ETS (Hyndman, state space)
	•	damped trend (Gardner-McKenzie)
	•	Theta
	•	Croston / SBA / TSB (intermittent demand)
	•	TBATS
	•	auto-ARIMA (Hyndman-Khandakar)
	•	STL + ETS
—
12.3
Econometric forecasting
—
	•	ARIMA / ARDL / ECM
	•	VAR and BVAR
	•	factor models
	•	dynamic regression with predictors (F11)
—
12.4
Machine learning for time series
—
	•	gradient boosting with lags and calendar variables
	•	N-BEATS / N-HiTS
	•	Temporal Fusion Transformer
	•	DeepAR
	•	LSTM
	•	foundation models (Chronos, TimesFM, Moirai: exploratory)
Rolling-origin validation, leakage control, baseline (F10.9). M4 and M5: simple combinations are hard to beat.
12.5
Forecast combination
—
	•	simple average (forecast combination puzzle)
	•	inverse-error weights
	•	Granger-Ramanathan
	•	BMA
	•	stacking
	•	FFORMA
	•	forecaster surveys (SPF, Blue Chip)
	•	linear vs logarithmic pooling
	•	extremizing (Satopää)
The simple average is always computed as a benchmark.
12.6
Evaluation metrics
	•	ME, MAE, RMSE, MAPE, sMAPE, MASE (Hyndman-Koehler), RMSSE, Theil U, WAPE
	•	probabilistic: pinball loss, CRPS, interval score (Winkler), log-score, empirical coverage, PIT, Brier (reliability, resolution, uncertainty)
—
Every forecast reported with skill score vs baseline and empirical interval coverage.
12.7
Uncertainty and intervals
—
	•	analytical intervals
	•	bootstrap (residual, block, sieve)
	•	conformal prediction (split, CQR, adaptive conformal inference, Gibbs-Candès)
	•	quantile regression forests
	•	fan charts
	•	density forecasts
—
12.8
Specialized forecasts
—
	•	corporate: drivers vs extrapolation, reference class forecasting (Kahneman-Lovallo), growth fade, analyst optimism bias
	•	macro: nowcasting (DFM, MIDAS, bridge), recession probit / logit (Estrella-Mishkin)
	•	hierarchical: bottom-up, top-down, MinT
	•	demography: cohorts, Lee-Carter, CBD
Equity returns: no short-term point forecast (F11.12).
12.9
Monte Carlo simulation
	•	standard error
	•	n = (z·σ/ε)²
	•	convergence tests
	•	variance reduction: antithetic, control variates, importance sampling, stratified, Latin hypercube, quasi-Monte Carlo (scrambled Sobol, Halton)
	•	schemes: Euler-Maruyama, Milstein, Andersen QE (Heston), exact CIR scheme (non-central chi-square), Brownian bridge
	•	processes: GBM, OU, CIR, Heston, SABR, jumps (Merton, Kou), variance-gamma, regime switching, correlation via Cholesky (F10.8) or copulas (F10.2)
	•	products: American options (Longstaff-Schwartz), path-dependent, Greeks (pathwise, likelihood ratio, bump)
—
12.10
Portfolio paths and scenario generators
—
	•	historical bootstrap (block)
	•	parametric Monte Carlo
	•	regime-conditioned scenarios
	•	retirement and decumulation projection (F9.5)
	•	goal success probability
	•	economic scenario generators (ESG): risk-neutral (martingale test, market-consistency test), real-world
Never mix the two worlds in a single calculation.
12.11
Scenarios, sensitivity, stress
—
	•	deterministic scenarios and scenario trees
	•	local sensitivity (tornado)
	•	global sensitivity (Sobol, Morris, PAWN)
	•	uncertainty analysis
	•	reverse stress test
	•	conditional forecasts (Waggoner-Zha)
Link F19 for risk aggregation.
12.12
Decision under uncertainty
—
	•	decision trees
	•	expected NPV
	•	value of information (EVPI, EVSI)
	•	real options (binomial, Black-Scholes, Datar-Mathews)
	•	queues (M/M/1, M/M/c, Erlang C; formulas F20.9)
	•	discrete-event simulation
—
12.13
Validation of simulators and forecasts
	•	moment tests
	•	martingale test
	•	comparison with closed form
	•	sensitivity to number of paths
	•	reproducibility (seed, F10.11)
	•	drift monitoring (PSI, F10.12)
—
One of the three validation protocols to harmonize.
F12 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F12-P01
Critical
12.1
Forecast without baseline or uncertainty measure
Added value is unverifiable
Mandatory baseline and interval
F12-P02
High
12.1
Forecasts not archived
Ex post evaluation impossible
Immutable log
F12-P03
High
12.1
Loss function not aligned with the decision
Wrong criterion optimized
Explicit loss
F12-P04
High
12.2
Holt-Winters on a series with a break
Distorted level and seasonality
Prior break detection
F12-P05
Medium
12.2
Croston on a continuous series
Ill-suited
Choice based on intermittency
F12-P06
High
12.2
MAPE on a series near zero
Explodes
MASE, RMSSE
F12-P07
High
12.4
Deep learning on short or very noisy series
Overfitting
Baseline and simple combinations
F12-P08
High
12.4
Foundation models presented as reliable
Exploratory status
Labeling
F12-P09
High
12.4
Random train/test split
Leakage
Rolling origin
F12-P10
Medium
12.5
Complex estimated weights when the simple average suffices
Forecast combination puzzle
Simple average as benchmark
F12-P11
High
12.6
MAPE or RMSE without skill score
No context
Skill vs baseline + coverage
F12-P12
High
12.7
Gaussian intervals for fat-tailed or bounded variables (rates, ratios, positive prices)
Wrong coverage
Bootstrap, conformal, transformation
F12-P13
High
12.7
Ignoring parameter and model uncertainty
Intervals too narrow
Bootstrap; combinations
F12-P14
Medium
12.8
Short-term point forecast of equity returns
Out-of-sample R² near zero
Probabilities; scenarios
F12-P15
High
12.8
Company growth extrapolated without fade
Systematic optimism
Reference class; fade
F12-P16
High
12.8
Nowcast without ragged edge or revisions
Bias
Release calendar
F12-P17
Critical
12.9
Monte Carlo when an exact closed form exists
Needless noise
Closed form
F12-P18
High
12.9
Discretely monitored barriers without correction
Bias (Broadie-Glasserman-Kou)
Barrier correction
F12-P19
High
12.9
Too few paths for extreme quantiles (99.9% VaR)
Huge estimation error
Computed number of paths; EVT
F12-P20
High
12.9
Euler for variance processes (Heston, CIR) without safeguard
Negative variance
Andersen QE, exact scheme
F12-P21
Medium
12.9
Simulation without seed
Not reproducible
Seed and generator logged
F12-P22
Critical
12.10
Mixing risk-neutral and real-world ESG in one calculation
Measure inconsistency
Strict separation
F12-P23
High
12.10
I.i.d. bootstrap of returns for long projections
Destroys dependence
Block bootstrap
F12-P24
High
12.11
Tornado on correlated variables treated as independent
Wrong ranking
Global sensitivity (Sobol)
F12-P25
High
12.12
Real options when flexibility is not exercisable or exclusive
Overvaluation
Check exercisability and exclusivity
F12-P26
Medium
12.12
EVPI taken for the real value of information
Upper bound
EVSI
F12-P27
Medium
12.13
Simulator not validated on known cases
Silent errors
Moment tests, closed form
F12 · Testable hypotheses and checks
	•	stability of the data-generating process
	•	representativeness of history
	•	no leakage
	•	interval calibration
F12 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Series forecast
F11.14 qualification, several models + baseline + combination + intervals + out-of-sample evaluation
F11.14, F12.1–12.7
Portfolio or goal path simulation
Bootstrap, Monte Carlo, success probability
F12.9, F12.10, F9.5
Model sensitivity and uncertainty analysis
Sobol, tornado, uncertainty propagation
F12.11, F19.11
Macro nowcasting
DFM, MIDAS, bridge with ragged edge
F11.11, F12.8, F15.8
F12 · Ownership rules and notes
	•	Longstaff-Schwartz: owner F12.9; called by F7.4.
	•	Queues: simulation F12.12, analytical formulas F20.9.
	•	Validation protocol: three places to harmonize (F4.6, F12.13, F19.4).
Family 13 — Quantitative Microeconomics
F13 · Identity card
Item
Content
Role
Supply and demand, elasticities (the core of the family), consumer, producer, market power, games, information, public economics, labor, pricing and customer value, microeconometrics.
Calls (upstream)
F1.2 (discounting), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
Called by (downstream)
F7.5, F8.8, F18 (elasticities, Marshall-Lerner), F9 (utility), F5.7 (survival), F10.9 (Shapley), F14.11 (Shapley), F15, F17
Owner of
	•	Elasticities and Marshall-Lerner condition (13.2)
	•	Utility and risk aversion: CRRA, CARA (13.3)
	•	Shapley value (13.6)
	•	Survival analysis (13.11)
	•	Cost-benefit analysis (13.8)
	•	HHI (market)
Content
12 sub-domains · 22 pitfalls (2 critical) · 3 N3 engine(s)
F13 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
13.1
Supply, demand, equilibrium
	•	demand and supply functions (linear, log-linear, CES)
	•	equilibrium, comparative statics
	•	consumer and producer surplus, deadweight loss
	•	price ceilings, floors, quotas, subsidies
	•	tax incidence: consumer share = ε_s / (ε_s − ε_d), with ε_d < 0
—
Distinguish legal and economic incidence.
13.2
Elasticities (core of F13)
	•	own-price elasticity (point, arc), cross, income, supply
	•	substitution elasticities (Allen, Hicks, Morishima)
	•	pass-through
	•	Marshall-Lerner condition ∣ε_X∣ + ∣ε_M∣ > 1
	•	Elasticity estimation (deterministic tree): 1) exogenous variation (experiment, A/B test, natural experiment) → direct estimation; 2) otherwise valid instrument → 2SLS (F10.6) with strength and endogeneity tests (Durbin-Wu-Hausman); 3) otherwise panel with fixed effects; 4) otherwise literature value with a wide interval, result labeled « not identified »
	•	demand systems: AIDS, QUAIDS, Rotterdam, translog, BLP (differentiated products), Slutsky constraints (adding-up, homogeneity, symmetry, negative semi-definiteness)
	•	dynamics: short vs long run (partial adjustment, Koyck, ARDL), supply elasticity (Nerlove), Engel’s law, elasticity of taxable income (ETI), labor elasticities (Frisch, Marshall, Hicks)
Checks: plausible sign and range, temporal stability, consistency with theory.
13.3
Consumer theory
—
	•	utilities (Cobb-Douglas, CES, Stone-Geary, quasi-linear, Leontief)
	•	Marshallian and Hicksian demands
	•	Roy’s identity, Shephard’s lemma, Slutsky equation
	•	compensating and equivalent variation
	•	revealed preferences (GARP, Afriat)
	•	intertemporal choice (Euler equation)
	•	risk: expected utility (CRRA, CARA), Arrow-Pratt premium ≈ ½·A·σ², certainty equivalent
	•	behavioral (scope to be validated): prospect theory, hyperbolic and quasi-hyperbolic discounting (β-δ)
Behavioral is descriptive, not an individual forecast; parameters to be sourced.
13.4
Producer theory and costs
—
	•	production functions (Cobb-Douglas, CES, translog, Leontief)
	•	returns to scale, MRTS
	•	cost minimization, cost structures
	•	economies of scale and scope
	•	experience curve (Wright’s law)
	•	estimation: Olley-Pakes, Levinsohn-Petrin, Ackerberg-Caves-Frazer
	•	stochastic frontier (SFA), DEA, Malmquist indices
DEA: method here, solution in F20.2.
13.5
Market power and market structures
	•	Lerner index L = (P − C)/P = 1/∣ε∣ (monopoly)
	•	HHI, CR4
	•	markup
	•	Cournot (n symmetric firms, P = a − bQ, cost c: q* = (a − c)/(b(n + 1)))
	•	Bertrand, Stackelberg
	•	monopolistic competition (Dixit-Stiglitz), Hotelling, logit and nested logit
	•	price discrimination (1st, 2nd, 3rd degree), Ramsey pricing, two-part tariff
	•	empirical measurement: Panzar-Rosse, Boone indicator, production-approach markup (De Loecker-Warzynski)
	•	mergers: UPP, GUPPI, diversion ratio, merger simulation
Authority HHI thresholds to be sourced and dated.
13.6
Game theory
equilibrium computation (support enumeration, Lemke-Howson)
	•	Nash (pure, mixed), dominance, subgame-perfect equilibrium, Bayesian games
	•	repeated games and collusion (discount-factor condition)
	•	bargaining (Nash, Rubinstein)
	•	signaling (Spence), adverse selection (Akerlof)
	•	Shapley value (synergies, SHAP)
	•	auctions (first price, Vickrey, English, revenue equivalence, winner’s curse)
—
13.7
Information and incentives
—
	•	principal-agent (participation, incentive compatibility)
	•	moral hazard
	•	insurance (Rothschild-Stiglitz)
	•	credit rationing (Stiglitz-Weiss)
	•	optimal compensation
—
13.8
Public economics and evaluation
	•	inequality: Lorenz, Gini, Theil, Atkinson
	•	revenue-maximizing tax rate (Diamond-Saez)
	•	cost-benefit analysis (social NPV, social discount rate ρ = δ + η·g, benefit-cost ratio, shadow prices, value of statistical life and time)
	•	externalities (Pigouvian tax, Coase, social cost of carbon, marginal abatement cost)
	•	public goods (Samuelson condition)
	•	contingent valuation, choice experiments, hedonic prices (Rosen)
	•	cost-effectiveness (ICER, QALY)
Links: F1.2 (discounting), F17 (policy evaluation).
13.9
Labor market (micro)
—
	•	labor supply
	•	Mincer equation ln w = α + β·S + γ·X + δ·X²
	•	return to education (IV)
	•	Oaxaca-Blinder decomposition
	•	minimum wage (monopsony, DiD)
	•	compensating differentials
Links F9.10 (human capital), F15.5.
13.10
Pricing and customer value
—
	•	optimal pricing (markup rule)
	•	Van Westendorp, Gabor-Granger
	•	conjoint analysis
	•	economic value to customer
	•	yield management (EMSR, overbooking)
	•	dynamic pricing
	•	CLV = m·r/(1 + d − r) (margin m, retention r, discount d; timing to be fixed)
	•	retention cohorts
Link F2.10 (CAC / LTV).
13.11
Microeconometrics
—
	•	discrete choice (multinomial logit and IIA limit, nested, mixed logit)
	•	Heckman selection
	•	Tobit
	•	count models (Poisson, negative binomial, zero-inflated)
	•	survival analysis (Kaplan-Meier, Cox, Schoenfeld test)
Links F5.7 (default hazard), F13.10 (churn).
13.12
General equilibrium (reference)
—
Edgeworth box, Walras: theory
Calibrated models (CGE) and input-output are in F15.
F13 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F13-P01
Critical
13.2
Price-quantity OLS on equilibrium points
Identification problem: neither supply nor demand is estimated
Selection tree; instrument or exogenous variation; otherwise « not identified »
F13-P02
High
13.2
Arc elasticity for large shocks
Degraded approximation
Point elasticity or full model
F13-P03
High
13.2
Constant elasticity over a wide price range
A linear demand has variable elasticity
Suitable specification (CES / log-log vs linear)
F13-P04
High
13.2
Instrument judged strong by F > 10 alone
Rule of thumb outdated for inference
Stock-Yogo, Anderson-Rubin
F13-P05
Medium
13.2
Short-run elasticity applied to a long horizon
Partial adjustment
Explicit short vs long run
F13-P06
High
13.1
Legal incidence confused with economic incidence
The burden depends on elasticities
Incidence formula
F13-P07
High
13.3
Behavioral (prospect theory) used to forecast an individual
Descriptive only
Label; sourced parameters
F13-P08
High
13.3
Risk aversion assumed uniform
Heterogeneity
Parameter range; sensitivity
F13-P09
High
13.4
Cobb-Douglas when the elasticity of substitution differs clearly from 1
Inadequate specification
CES or translog
F13-P10
High
13.4
DEA with too small a sample (rule n ≥ max{m·s, 3(m + s)}) or outliers
Non-discriminating frontier
Size check; super-efficiency
F13-P11
Medium
13.4
TFP read as innovation
Measurement residual
Label
F13-P12
Critical
13.5
HHI without defining the relevant market
Concentration depends on the definition
Hypothetical monopolist test
F13-P13
High
13.5
Undated HHI thresholds
Thresholds have changed (US: 2,500 until 2023, 1,800 since the December 2023 guidelines)
Threshold, jurisdiction and date in the input
F13-P14
High
13.5
Cournot on strongly differentiated products
Homogeneity assumption
Differentiated Bertrand, logit
F13-P15
High
13.6
Nash as a prediction without examining equilibrium multiplicity
Multiple equilibria; bounded rationality
List all equilibria
F13-P16
High
13.8
Social discount rate applied without sensitivity
Result dominated by ρ
Range of ρ; sensitivity
F13-P17
Medium
13.8
Value of statistical life not sourced by jurisdiction
Policy parameter
Parameterize and date
F13-P18
High
13.9
Mincer equation by OLS with endogenous education
Ability bias
IV
F13-P19
High
13.10
CLV with constant retention under heterogeneous or declining churn
Overstates value
BG/NBD, Pareto/NBD
F13-P20
Medium
13.10
CLV timing not specified
Gap of a factor (1 + d)
Fixed convention
F13-P21
High
13.11
Multinomial logit with close alternatives (IIA)
Unrealistic substitutions
Nested or mixed logit
F13-P22
High
13.11
Survival without proportionality test (Cox)
Misspecified model
Schoenfeld test
F13 · Testable hypotheses and checks
	•	identification (valid and strong instruments)
	•	exogeneity
	•	aggregation
	•	stability of preferences
	•	market definition
F13 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Market analysis
Elasticities, structure, incidence of a shock or tax
F13.1, F13.2, F13.5
Merger or pricing policy impact analysis
UPP, GUPPI, merger simulation, markup
F13.5, F13.10
Cost-benefit analysis
Social NPV, discount-rate sensitivity, externalities
F13.8, F1.2
F13 · Ownership rules and notes
	•	Marshall-Lerner: owner F13.2; called by F8.8 and F18.
	•	Utility and risk aversion: owner F13.3; called by F9.
	•	Shapley value: owner F13.6; called by F10.9 (SHAP) and F14.11.
	•	Survival analysis: owner F13.11; called by F5.7.
	•	Boundary F13.8 / F17.7 for policy evaluation: to be settled.
Family 14 — Price and Quantity Indices
F14 · Identity card
Item
Content
Role
The choice of index formula is settled once here and reused by F1.8 (deflation), F2 (price-volume), F8.3 (real exchange rate) and F15 (GDP, inflation).
Calls (upstream)
F1.8 (deflation), F10 (hedonic regression)
Called by (downstream)
F1.8, F2.12, F8.3, F15, F17, F18.2
Owner of
	•	Index formulas (Laspeyres, Paasche, Fisher, Törnqvist, Lowe)
	•	Elementary indices (Jevons, Dutot, Carli)
	•	Chaining and rebasing
	•	PPP (EKS, Geary-Khamis)
	•	Price-volume-mix decomposition (14.11)
	•	Composite indices (14.10)
Content
12 sub-domains · 21 pitfalls (2 critical) · 3 N3 engine(s)
F14 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
14.1
Foundations
	•	value index = price index × quantity index
	•	Laspeyres P_L = Σp₁q₀/Σp₀q₀
	•	Paasche P_P = Σp₁q₁/Σp₀q₁
	•	Fisher = √(P_L·P_P)
	•	Törnqvist = Π(p₁/p₀)^((s₀+s₁)/2)
	•	Marshall-Edgeworth, Walsh, Lowe, Young
	•	rebasing, rates of change, reference periods
—
—
14.2
Elementary indices
	•	Jevons (geometric mean of price relatives)
	•	Dutot
	•	Carli
	•	harmonic
	•	inequality Carli ≥ Jevons ≥ harmonic
	•	CPD (country-product-dummy)
	•	imputation of missing prices (carry-forward vs imputation)
	•	seasonal products
	•	unit values
Jevons by default if substitution is plausible, Dutot for homogeneous products, avoid Carli.
14.3
Choice of aggregation formula (selection rule of F14)
—
	•	axiomatic approach (identity, proportionality, commensurability, reversibility, factor reversal, monotonicity, circularity)
	•	economic approach (Konüs index: under homothetic preferences P_L ≥ P_K ≥ P_P)
	•	superlative indices (Fisher, Törnqvist, Walsh)
	•	tree: real time → Lowe or modified Laspeyres; ex post → Fisher or Törnqvist; spatial comparison → multilateral (14.6)
—
14.4
Chaining, rebasing, splicing
—
	•	chaining vs fixed base, chain drift
	•	series splicing (overlap, movement, mean)
	•	chain-linked volume indices (ESA 2010 / SNA 2008 practice)
Chain-linked volumes are not additive. Implicit deflator = nominal value / volume.
14.5
Quality and new products
—
	•	matched-model
	•	hedonic (time-dummy, imputation, characteristics)
	•	quality adjustment by option cost
	•	new goods (reservation price, Hausman)
	•	shrinkflation (per-unit adjustment)
—
14.6
Big data and multilateral indices
—
	•	scanner data, web scraping
	•	GEKS, GEKS-Törnqvist, Geary-Khamis, CCDI, weighted TPD
	•	rolling window (RYGEKS), splicing methods (WISP, window, movement, mean)
	•	trimming and « dumping » filters
Central risk: chain drift on high-turnover data.
14.7
Inflation: measurement and decomposition
	•	CPI, HICP, GDP deflator, consumption deflator (PCE), producer prices, import and export prices
	•	annual change, monthly change, annualization (3 months: (I_t/I_{t−3})⁴ − 1), base effect, carry-over
	•	contributions by item (fixed-weight Laspeyres: ω_i·(I_i,t − I_i,t−12)/I_t−12, indices on the same base 100)
	•	core inflation (ex food and energy, trimmed mean Dallas Fed-type, weighted median Cleveland Fed-type, sticky-price Atlanta Fed-type, common component by factors)
	•	inflation by income quintile, personalized inflation
Owner-occupied housing treatment differs between US CPI and HICP.
14.8
Specific price indices
—
	•	real estate (repeat sales Case-Shiller-type, hedonic, SPAR, stratification, Eurostat RPPI)
	•	wages and labor cost (ECI)
	•	producer prices, rents, services
	•	transaction vs appraisal (smoothing, F9.11)
—
14.9
Volumes, productivity, parities
—
	•	industrial production, real GDP
	•	TFP via Törnqvist indices (KLEMS)
	•	terms of trade (P_x/P_m)
	•	PPP (EKS / GEKS-Fisher, Geary-Khamis, international dollars)
	•	spatial comparisons
—
14.10
Composite indices
—
	•	normalization (min-max, z-score, rank)
	•	weighting (equal, PCA, DFM, inverse volatility)
	•	linear vs geometric aggregation (compensability)
	•	robustness (Monte Carlo on weights)
	•	examples: financial conditions indices (GS, NFCI), diffusion indices, PMI (% rising + 0.5 × % unchanged), leading indicators, macro surprises
Every composite is a heuristic; weight sensitivity published.
14.11
Corporate applications
	•	contract indexation P = P₀·(a + b·I/I₀)
	•	price revision clauses, rent indices
	•	price-volume-mix decomposition: ΔV = Σq₀Δp + Σp₀Δq + ΣΔpΔq, with explicit allocation of the cross term (sequential, symmetric, Shapley)
	•	currency, scope, organic effects
Contractual use: official published index (provisional vs final, rounding), never a recomputed value. Parameterized by jurisdiction.
14.12
Cross-cutting checks
—
	•	identity V = P × Q (exact Fisher)
	•	Paasche ≤ Fisher ≤ Laspeyres order under normal substitution
	•	circularity gap chained vs direct
	•	base and publication date
	•	series breaks on methodological change
	•	units and currency
	•	deflator consistent with the flow’s scope
—
F14 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F14-P01
High
14.1
Laspeyres index presented as cost of living
Substitution bias
Ex post Fisher or Törnqvist; document the bias
F14-P02
High
14.2
Carli used as elementary index
Upward bias, violates reversibility
Jevons or Dutot
F14-P03
High
14.2
Unit values used as prices
No quality control (mix)
Constant-quality prices; flag
F14-P04
High
14.2
Missing prices imputed by prolonged carry-forward
Frozen prices, understated inflation
Imputation; duration limit
F14-P05
Critical
14.4
Growth contributions by simple subtraction of chain-linked volumes
Chain-linked volumes are not additive
Specific contribution formula
F14-P06
High
14.4
Series splicing without overlap period
Level break
Overlap, movement or mean
F14-P07
High
14.4
Chain drift on high-turnover data
Cumulative bias
Multilateral (GEKS, rolling window)
F14-P08
High
14.5
Matched-model alone for short-life-cycle products
Obsolescence bias
Hedonic, time-dummy
F14-P09
High
14.5
Uncorrected shrinkflation
Masked price increase
Per-unit adjustment
F14-P10
High
14.7
CPI read as exact cost of living
CPI ≠ Konüs index
Label; quintile indices
F14-P11
High
14.7
« Ex food and energy » inflation as core in a multi-sector supply shock
Arbitrary exclusion
Weighted median, trimmed, sticky-price
F14-P12
High
14.7
Item contributions with indices on different bases
Wrong computation
Rebase on the same base 100
F14-P13
Medium
14.7
US CPI and HICP compared without owner-occupied housing treatment
Different definitions
Comparability notice
F14-P14
Medium
14.7
Annualizing a noisy monthly or quarterly change
Amplifies noise
Moving average; intervals
F14-P15
High
14.8
Appraisal-based real estate index taken as transactions
Smoothing
Repeat sales, hedonic
F14-P16
Medium
14.9
PPP applied to financial transactions
Concept for consumption comparison
Reserve for real comparisons
F14-P17
High
14.10
Composite presented as an objective measure
Weight-dependent heuristic
Weight sensitivity published
F14-P18
Medium
14.10
Linear aggregation with full compensability
An extreme component offsets the others
Geometric mean; test
F14-P19
Critical
14.11
Contractual indexation with a recomputed rather than published value
Non-compliant (provisional/final, rounding)
Official published index; parameterized jurisdiction
F14-P20
High
14.11
PVM cross term allocated arbitrarily
Order-dependent results
Explicit choice: sequential, symmetric, Shapley
F14-P21
High
14.12
Deflator inconsistent with the scope of the flow
Distorted real values
Scope check
F14 · Testable hypotheses and checks
	•	substitution (price-quantity correlation)
	•	stability of weights
	•	quality homogeneity
	•	availability of quantities
	•	missing data
F14 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Conversion to real terms and comparisons
Index choice, rebasing, splicing, checks
F14.1–14.4, F14.12
Inflation decomposition
Contributions, underlying measures, base effects
F14.7
Price-volume-mix decomposition of a revenue or margin change
Price, volume, mix, currency, scope effects
F14.11, F2.12
F14 · Ownership rules and notes
	•	PPP: owner F14.9; called by F8.3.
	•	Price-volume-mix: owner F14.11; called by F2.12.
	•	Composite indices: owner F14.10; called by F15, F17.11, F18.7, F19.
Family 15 — Quantitative Macroeconomics
F15 · Identity card
Item
Content
Role
Structure and dynamics of the economy: national accounts, growth, cycle, inflation, labor, aggregate demand, structural models, indicators, demography, financial cycles, plausibility bounds. F16: money and banks; F17: policies; F18: international trade.
Calls (upstream)
F11 (Kalman, HP, regimes), F12.8 (nowcasting), F14 (indices), F13
Called by (downstream)
F3.2 (bounds on g), F5.3, F5.8, F16.2, F17, F18, F19.14
Owner of
	•	Output gap, r*, NAIRU (15.3, 15.5)
	•	Leontief input-output (15.1)
	•	Growth accounting (15.2)
	•	Okun’s law, Phillips curve (15.4, 15.5)
	•	Plausibility bounds library (15.11)
Content
11 sub-domains · 22 pitfalls (2 critical) · 4 N3 engine(s)
F15 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
15.1
National accounts
	•	GDP identities (production, expenditure, income)
	•	value added, sector accounts
	•	S − I = CA (external identity; BoP detail in F18)
	•	sectoral balances (Godley)
	•	saving rate, profit share, distribution of value added, carry-over growth
	•	input-output (Leontief: x = (I − A)⁻¹·d, output and employment multipliers, Ghosh)
	•	social accounting matrix
	•	stock-flow consistent (SFC) models
Checks: identities verified, statistical residual, contributions via F14.4, vintages and revisions.
15.2
Growth and productivity
—
	•	growth accounting (Solow: g_Y = α·g_K + (1 − α)·g_L + g_A)
	•	capital stock (perpetual inventory K_t = (1 − δ)K_{t−1} + I_t)
	•	Solow-Swan (k* = (s/(n + g + δ))^(1/(1−α)), golden rule)
	•	β and σ convergence
	•	endogenous growth (AK, Romer)
	•	potential growth by production function
—
15.3
Cycle and output gap
	•	Sahm rule (3-month average unemployment rise of at least 0.5 pt above its 12-month low)
	•	yield curve slope, PMI, leading indicators, diffusion index
	•	output gap (HP, production function, unobserved components, Blanchard-Quah, Hamilton, Beveridge-Nelson)
	•	dating (Bry-Boschan, NBER, CEPR), classical vs growth cycle
	•	recession probability (probit, logit, Markov-switching F11.8)
	•	structural balance (cyclically adjusted, semi-elasticities to be sourced)
	•	r* (Holston-Laubach-Williams via F11.7)
Owner of output gap and r*.
15.4
Inflation: dynamics and models
—
	•	Phillips curve (classical, expectations-augmented, New Keynesian π_t = β·E_t π_{t+1} + κ·x_t, hybrid, non-linear)
	•	expectations (surveys, breakevens F5.1)
	•	supply-demand decomposition (sign-restricted SVAR, price-quantity sign decomposition Shapiro / SF Fed-type, Bernanke-Blanchard)
	•	deflator decomposition (unit labor cost + unit profit + unit taxes, ECB-type)
	•	pass-through (exchange rate F8.8, energy)
	•	wage-price loop
	•	quantity theory and velocity, Cagan model
No supply/demand decomposition without explicit identification assumptions. Link F14.7 for measurement.
15.5
Labor market
	•	unemployment rate, participation rate, underemployment
	•	unit labor cost (ULC)
	•	v/u tightness
	•	equilibrium unemployment u* = s/(s + f)
	•	Okun’s law (differences or gap)
	•	Beveridge curve
	•	matching function (Cobb-Douglas)
	•	NAIRU / NAWRU (Kalman F11.7)
	•	wage Phillips curve
	•	hysteresis
Owner of NAIRU.
15.6
Aggregate demand and multipliers
	•	simple Keynesian multiplier 1/(1 − c(1 − t) + m)
	•	consumption (permanent income, life cycle, Euler equation)
	•	investment (Tobin’s Q, accelerator, Jorgenson user cost)
	•	inventory cycle
	•	IS-LM, AD-AS
	•	estimated fiscal multipliers (Blanchard-Perotti SVAR, Romer-Romer narrative, local projections, state dependence: zero lower bound, slack)
—
15.7
Structural macro models (later phase)
—
	•	RBC, New Keynesian DSGE (Smets-Wouters, Bayesian estimation, log-linearization, Blanchard-Kahn / Sims gensys)
	•	HANK, OLG
	•	central-bank semi-structural models
	•	large macroeconometric models
	•	CGE (GTAP)
	•	climate-economy IAM
Checks: Blanchard-Kahn, identification, prior sensitivity. Conditional-scenario tool, not a short-term forecaster; Lucas critique to document.
15.8
Cyclical indicators
	•	catalog: PMI / ISM, business surveys, ZEW, Ifo, industrial production, retail sales, orders, jobless claims, building permits, electricity consumption, high-frequency data
	•	standard transformations (m/m, y/y, 3-month average, z-score)
	•	surprise = actual − standardized consensus
	•	release calendar, revisions
—
Nowcasting engine in F12.8.
15.9
Households, demography, pensions
	•	dependency ratio
	•	household saving rate
	•	debt service ratio
	•	wealth/income ratio (Piketty’s β = s/g as a long-run regime)
	•	pay-as-you-go pensions (equilibrium contribution rate, Aaron condition)
	•	demographic projections (F12.8)
—
15.10
Financial cycles and imbalances
—
	•	credit-to-GDP gap (one-sided HP, λ = 400,000 per Basel)
	•	debt service
	•	house prices to income and rents
	•	early-warning indicators of banking crises (Borio-Drehmann)
	•	explosive bubble tests (SADF, GSADF of Phillips-Shi-Yu), LPPLS
Links F14.10 (financial conditions), F16, F17, F19.
15.11
Plausibility bounds library
reference ranges sourced by country and period: inflation, growth, unemployment, real interest rate, potential nominal growth
—
Serve as checks for other families (e.g. terminal g ≤ potential nominal growth, F3.2). Each bound carries its source and date.
F15 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F15-P01
High
15.1
Input-output with large shocks (fixed coefficients)
No substitution: upper bound of effects
Interpret as a bound; CGE for substitution
F15-P02
High
15.1
Using revised / unrevised data without vintage
Large revisions
Vintages
F15-P03
High
15.2
TFP as a measure of innovation
Residual: measurement errors, capacity utilization
Label; correct for utilization
F15-P04
High
15.2
Solow as a short-term forecasting tool
Long-run model
Reserve for long run
F15-P05
Critical
15.3
Point output gap as a precise input
Large revisions (Orphanides-van Norden)
Mandatory uncertainty band
F15-P06
High
15.3
Sahm rule as a forecast
Retrospective trigger indicator
Label as signal
F15-P07
High
15.3
Structural balance with undated semi-elasticities
Depend on country and period
To be sourced, dated
F15-P08
High
15.4
Supply/demand decomposition without identification assumptions
Arbitrary results
Explicit assumptions
F15-P09
High
15.4
Phillips curve assumed stable
Slope varies with regime
Stability test
F15-P10
Medium
15.4
Breakevens read as pure expectations
Risk and liquidity premia
Surveys in parallel
F15-P11
High
15.5
Okun’s law as a stable relation
Variable coefficient; jobless recoveries
Stability test
F15-P12
Medium
15.5
NAIRU as a point value
Wide uncertainty
Uncertainty band
F15-P13
High
15.6
Single multiplier imported from another country or era
State dependence
Regime-conditional multiplier
F15-P14
High
15.6
Static multiplier near full employment
Crowding out
Regime
F15-P15
High
15.7
DSGE as a short-term forecasting tool
VAR and DFM often beat it
Conditional scenario only
F15-P16
Medium
15.7
Untested priors
Results depend on priors
Sensitivity
F15-P17
High
15.8
Unstandardized macro surprise
Non-comparable scales
Surprise = (actual − consensus)/standard deviation
F15-P18
Medium
15.8
Cyclical indicator used with reference date, not release date
Look-ahead
Release calendar
F15-P19
High
15.9
Piketty’s β = s/g ratio used as a forecast
Long-run regime
Label
F15-P20
High
15.10
Credit-to-GDP gap with two-sided HP in real time
End-of-sample bias
One-sided HP (λ = 400,000)
F15-P21
Critical
15.10
Bubble test used as a timing signal
Detects ex post; false alarms
Label indicator, not timing
F15-P22
High
15.11
Plausibility bounds without source or date
Unauditable check
Source and date for each bound
F15 · Testable hypotheses and checks
	•	parameter stability (Phillips, Okun)
	•	data quality and revisions
	•	potential measurement
	•	regime (zero lower bound, openness)
	•	shock identification
F15 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Country macro diagnostic
Cycle, inflation, labor, external, debts, recession probability, no forecast
F15.1–15.10, F17.6, F18
Inflation analysis
F14.7 decomposition, core, supply vs demand, expectations, pass-through, wage pressure, Phillips slope
F14.7, F15.4, F15.5, F8.8
Shock and transmission scenario
VAR, multipliers, DSGE, with intervals
F11.5, F15.6, F15.7
Dating and recession probability
Probit, Markov-switching, Sahm rule
F15.3, F11.8, F12.8
F15 · Ownership rules and notes
	•	r*, NAIRU, output gap: owners F15.3 / F15.5; F11.7 provides the engine; F5.3, F17, F3.2 call them.
	•	Input-output: owner F15.1; F18.6 turns it into trade-in-value-added decompositions.
	•	Duplicate to settle: recession probit/logit in F12.8 and F15.3.
	•	Erroneous reference to fix: the HP filter is called by F15.3 and F15.10 (not by a non-existent « F15.12 »).
Family 16 — Money and the Banking System
F16 · Identity card
Item
Content
Role
Monetary and banking mechanics: aggregates, credit, bank balance sheets, soundness and liquidity, stress tests, systemic risk. Monetary policy decisions belong to F17.
Calls (upstream)
F5 (duration, rates, credit), F11.6 (cointegration), F12.11 (scenarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
Called by (downstream)
F2.10, F17.4, F17.9, F19.6, F15.10
Owner of
	•	CET1, LCR, NSFR, RWA, leverage ratio, MDA, IRRBB (16.4)
	•	Credit impulse, bank pass-through (16.2)
	•	Monetary aggregates and central bank balance sheets (16.1)
	•	Bank Z-score (16.4)
Content
10 sub-domains · 22 pitfalls (3 critical) · 4 N3 engine(s)
F16 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
16.1
Monetary aggregates and central bank balance sheets
	•	monetary base, M1, M2, M3 (zone-specific definitions), M3 counterparts
	•	nominal and real growth
	•	velocity V = nominal GDP / M
	•	central bank balance sheet: assets / liabilities, reserves, excess reserves, size as % of GDP, autonomous liquidity factors, Treasury account and liquidity-absorbing facility (US: TGA, RRP)
	•	Divisia aggregates (user cost, Törnqvist F14.1)
	•	money multiplier m = (1 + c)/(c + r)
—
Checks: M3 = counterparts identity, constant-exchange-rate series, securitization and reclassification adjustment, flow = Δstock − revaluations − reclassifications. Heuristic: « net liquidity » = central bank assets − Treasury account − liquidity absorption (context, no established causality).
16.2
Credit and bank-channel transmission
	•	credit growth, credit/GDP
	•	credit impulse (change in flow relative to GDP, Biggs-Mayer-Pick)
	•	debt service ratio (BIS)
	•	credit condition surveys (net balance)
	•	rejection rate, lending spreads
	•	pass-through of the policy rate to lending and deposit rates (ARDL / ECM, F11.6)
	•	hike / cut asymmetry
	•	rate fixation period and variable-rate debt share
—
16.3
Rates and money market
	•	rate corridor (deposit facility, main operation, marginal facility)
	•	€STR, SOFR, effective fed funds
	•	spreads vs policy rate
	•	ex ante and ex post real rate (F1.8)
	•	post-Libor transition (ISDA fallback spreads)
—
Primitives in F5.9 and F5.3.
16.4
Bank analysis (owner of regulatory ratios)
	•	RWA (standardized, IRB, finalized Basel III output floor)
	•	CET1 = CET1/RWA, Tier 1, total capital, leverage ratio, TLAC / MREL
	•	buffers (conservation, countercyclical, G-SIB, Pillar 2)
	•	distance to maximum distributable amount (MDA)
	•	LCR = HQLA / 30-day net outflows
	•	NSFR = available / required stable funding
	•	NIM, ROTE, cost-to-income, cost of risk, NPL, coverage ratio, Texas ratio, loan-to-deposit, tangible equity
	•	bank Z-score z = (ROA + E/A)/σ(ROA)
	•	bank DuPont
	•	deposit beta (cumulative, per cycle)
	•	unrealized losses on HTM securities
	•	share of uninsured deposits
	•	funding concentration
	•	IRRBB: EVE and NII-at-risk, six regulatory shocks (parallel up / down, steepener, flattener, short-rate up / down), duration gap, repricing gap (F5.2)
Regulatory formulas parameterized by text, jurisdiction and version, never hard-coded. Thresholds and dates to be sourced by jurisdiction.
16.5
ALM, behavioral models and transfer pricing
—
	•	non-maturity deposits (stable vs volatile core, replicating portfolio)
	•	prepayments
	•	FTP (funds transfer pricing)
	•	static and dynamic NII simulation
—
16.6
Bank stress tests
—
	•	macro scenario (F12.11, F15.7) → satellite models (conditional PD / LGD: Wilson, Merton-Vasicek, F5.7) → credit losses → projected NII → RWA → post-stress CET1
	•	static vs dynamic balance sheet
	•	reverse stress test (F19.9)
A stress test is a conditional projection, never a forecast. Assumptions exposed in assumptions.
16.7
Systemic risk and contagion
—
	•	CoVaR / ΔCoVaR, MES, SRISK
	•	interbank network (Eisenberg-Noe, DebtRank)
	•	fire sales
	•	CISS-type systemic stress index
	•	G-SIB score (size, interconnectedness, substitutability, complexity, cross-border activity)
	•	absorption ratio (F9.8)
Vulnerability indicators, not crisis forecasts.
16.8
Runs and funding fragility
—
	•	Diamond-Dybvig framework (multiple equilibria)
	•	high-frequency deposit-flight indicators
	•	depositor concentration
	•	money market funds (liquid-asset thresholds, March 2020)
—
16.9
Payments, digital money, stablecoins (scope to be validated)
—
	•	deposit → CBDC substitution (holding-cap scenarios)
	•	stablecoins as reserve liability (F6.6)
	•	payment system volumes
Presented as scenarios.
16.10
Money and prices in the long run
—
	•	money demand M/P = f(y, i) (cointegration, F11.6)
	•	seigniorage = Δbase/P, inflation tax
	•	Baumol-Tobin
	•	empirical Fisher effect
	•	Wicksellian natural rate
Cagan in F15.4.
F16 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F16-P01
High
16.1
Money multiplier as a causal mechanism under abundant reserves
Money is largely endogenous
Label; reserve for scarce-reserve regime
F16-P02
High
16.1
Quantity theory MV = PT as a short-term forecast
Unstable V
Heuristic
F16-P03
High
16.1
Aggregates uncorrected for securitizations, reclassifications, FX
Flow ≠ change in stock
Flow = Δstock − revaluations − reclassifications; constant exchange rates
F16-P04
Medium
16.1
« Net liquidity » read as a causal relation
Context indicator
Label heuristic
F16-P05
High
16.1
M1/M2/M3 definitions mixed across zones
Not comparable
Definition by zone
F16-P06
High
16.2
Credit-to-GDP gap with two-sided HP filter in real time
End-of-sample bias
One-sided version (F15.10)
F16-P07
Medium
16.2
Pass-through assumed symmetric
Hike / cut asymmetry
Asymmetric ARDL / ECM
F16-P08
High
16.3
Post-Libor fallback spreads applied without checking the contract
Legacy contracts
Contract-level parameterization
F16-P09
Critical
16.4
Hard-coded regulatory formulas
They change by text, jurisdiction, version
Parameterization by text / jurisdiction / version
F16-P10
High
16.4
Industrial ratios (BFR, net debt / EBITDA) on a bank
Invalid for financial institutions
Bank ratios; F16.4
F16-P11
High
16.4
CAMELS used as a calculation
Confidential supervisory rating
Public proxies only
F16-P12
Critical
16.4
Book equity taken for economic equity
Unrealized HTM losses, uninsured deposits (SVB 2023)
Mark-to-market HTM; uninsured deposits; funding concentration
F16-P13
High
16.4
Phased-in and fully loaded CET1 mixed
Significant gaps
Explicit version
F16-P14
Medium
16.4
LCR / NSFR compared across jurisdictions without calibration
HQLA and outflow rates differ
Jurisdiction parameters
F16-P15
High
16.4
IRRBB with parallel shock only
Ignores steepening and short rates
Six regulatory shocks
F16-P16
Critical
16.5
Behavioral model calibrated on a low-rate cycle applied to a fast hiking cycle
Deposit beta underestimated
Hiking stress; recalibration
F16-P17
High
16.6
Stress test read as a forecast
Conditional projection
Assumptions in assumptions
F16-P18
Medium
16.6
RWA sensitivity ignored
Post-stress CET1 distorted
Model RWAs
F16-P19
High
16.7
CoVaR / SRISK as crisis forecasts
Sensitive to window and network data
Vulnerability indicators; sensitivity
F16-P20
High
16.8
Run model quantified as a probability
Multiple equilibria, not predictable
No probability
F16-P21
Medium
16.9
CBDC scenarios presented as forecasts
Scenarios
Label
F16-P22
High
16.10
Money demand estimated in levels without cointegration
Spurious regression
F11.6
F16 · Testable hypotheses and checks
	•	stability of money demand
	•	reserve regime (scarce or abundant)
	•	consistency of definitions across jurisdictions
	•	quality of balance-sheet data (scope, consolidation)
	•	stability of deposit betas
F16 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Bank diagnostic
Solvency, liquidity, profitability, asset quality, rate sensitivity, funding concentration
F16.4, F16.5, F5.2, F2.10
Monetary and credit analysis of a zone
Aggregates, credit impulse, pass-through, conditions
F16.1–16.3, F11.6, F15.10
Bank stress test
Scenario → satellites → losses → NII → RWA → CET1
F16.6, F12.11, F5.7, F19.9
System liquidity monitoring
Net-liquidity heuristic, corridor, repo
F16.1, F16.3, F5.9
F16 · Ownership rules and notes
	•	CET1, LCR, NSFR, RWA, leverage ratio: owner F16.4; F2.10 calls them.
	•	Stress tests: scenario methodology F12.11; aggregation and plausibility F19.9; bank application F16.6.
	•	Stablecoins: owner F6.6; F16.9 calls them.
Family 17 — Economic and Monetary Policies
F17 · Identity card
Item
Content
Role
Applies the tools of F15 and F16 to public policy decisions. Principle: distinguish what policy does (rule, decision), what markets expect and how the economy reacts. Every policy evaluation carries its identification problem: policy reacts to the economy.
Calls (upstream)
F15.3 and F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
Called by (downstream)
F5.8, F18.8, F5.9, F15, F8
Owner of
	•	Taylor rule, shadow rate (17.1)
	•	Implied policy decision probabilities (17.2)
	•	Public debt dynamics, DSA, stabilizing primary balance (17.6)
	•	Fiscal measure evaluation (17.7)
Content
11 sub-domains · 20 pitfalls (2 critical) · 4 N3 engine(s)
F17 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
17.1
Monetary policy rules (owner)
	•	Taylor (1993) i = r* + π + 0.5(π − π*) + 0.5·output gap
	•	variants (coefficient 1 on the gap, inertial with smoothing ρ, unemployment-based, Mankiw, Orphanides real-time)
	•	observed − rule gap
	•	Taylor principle (inflation coefficient > 1)
	•	shadow rate (Wu-Xia, Krippner)
—
Inputs r*, π*, output gap (F15.3, F11.7): uncertainty band mandatory.
17.2
Rate expectations and surprises
	•	probability of a move p = (implied rate − current rate)/(rate after move − current rate), via OIS and futures with convexity adjustment (F5.9)
	•	implied path, surveys (primary dealers, dots, SPF)
	•	high-frequency surprises (Kuttner, Gürkaynak-Sack-Swanson: « target rate » and « path » factors)
	•	event studies (F4.10)
—
17.3
QE, QT, forward guidance
—
	•	announcement effect decomposition (signaling, portfolio, term premium via ACM F5.3, liquidity)
	•	effect per 100 bn tranche or as % of GDP (to be sourced)
	•	QT (pace, caps, effect on reserves and money market, F16.1)
	•	YCC
—
17.4
Monetary policy transmission
—
	•	SVAR (Cholesky, signs)
	•	external-instrument VAR (Gertler-Karadi)
	•	narrative (Romer-Romer)
	•	local projections (F11.5)
	•	channels (rates, credit, exchange rate F8, asset prices, expectations)
	•	hike / cut asymmetry
	•	price puzzle (sign test)
	•	lags
Checks: plausible sign and range of responses, break test before / after 2008 (F11.8), IRF intervals.
17.5
Monetary policy regimes
—
	•	inflation targeting, price-level targeting, AIT
	•	exchange-rate peg, currency board, dollarization
	•	negative rates and effective floor
	•	anchoring of expectations
	•	rule comparison by loss function L = Var(π) + λ·Var(gap)
	•	Taylor frontier
	•	commitment vs discretion (F15.7)
Exchange-rate regime classification in F8.8.
17.6
Public finances and sustainability (owner)
	•	primary balance
	•	structural balance (cyclically adjusted, F15.3)
	•	fiscal impulse
	•	gross and net debt (Maastricht vs ESA)
	•	implicit interest rate
	•	average residual maturity, maturity profile, gross financing needs
	•	debt dynamics d(t+1) = ((1 + r)/(1 + g))·d(t) − pb(t+1) + stock-flow adjustment
	•	stabilizing primary balance pb* = ((r − g)/(1 + g))·d
	•	DSA (baseline, shocks to growth, rates, exchange rate, primary balance, contingent liabilities, fan chart)
	•	stochastic DSA (VAR + Monte Carlo)
	•	Bohn fiscal reaction function
	•	fiscal fatigue and fiscal space (Ghosh et al.)
	•	S1 / S2 indicators
	•	generational accounting
r = average effective rate (interest / previous-period debt). Called by F5.8 and F18.8.
17.7
Fiscal measures and evaluation
—
	•	net cost of a measure (gross cost − induced tax returns)
	•	F15.6 multipliers by state of the economy
	•	revenue elasticity to GDP
	•	marginal and average effective tax rate
	•	progressivity (Kakwani, Reynolds-Smolensky)
	•	METR / EATR
	•	reform microsimulation
	•	incidence (F13.1)
	•	ex post evaluation (DiD, synthetic control F11.9)
—
17.8
Exchange rate, reserves, capital controls (uses)
—
	•	reserve adequacy (ARA, Greenspan-Guidotti)
	•	carry cost of reserves
	•	sterilized vs unsterilized interventions
	•	Chinn-Ito index
	•	trilemma
Tools in F8.8.
17.9
Macroprudential policy
—
	•	countercyclical buffer (credit-to-GDP gap, F15.10)
	•	LTV / DTI / DSTI caps
	•	cost-benefit calibration of capital requirements
	•	effect lags
—
17.10
Supply-side, social and climate policies (scope to be validated)
—
	•	minimum wage (F13.9)
	•	optimal unemployment insurance (Baily-Chetty)
	•	pension reforms (F15.9)
	•	competition policy (F13.5)
	•	carbon pricing and marginal abatement cost (F13.8)
	•	cost-benefit analysis (F13.8)
—
17.11
Stance and uncertainty indices
	•	policy rate gap to r*
	•	fiscal stance (impulse)
	•	financial conditions (F14.10)
	•	policy uncertainty and communication « tone » indices
—
To be labeled heuristics, sensitivity published.
F17 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F17-P01
Critical
17.1
Taylor rule as a prediction of the decision
No central bank applies it mechanically
Rule / market / consensus comparison; bands
F17-P02
High
17.1
Point output gap without band
Strong revisions
Band
F17-P03
High
17.1
Linear rule at the zero bound without shadow rate
Infeasible negative rate
Shadow rate
F17-P04
Medium
17.1
Inflation coefficient ≤ 1
Indeterminacy (Taylor principle)
Determinacy check
F17-P05
High
17.2
Implied probabilities read as real probabilities
Risk and liquidity premia
Explicit mention; convexity
F17-P06
High
17.3
One-day window to measure an announcement effect
Contamination by other news
Narrow windows; factors
F17-P07
High
17.3
Linear extrapolation of effects estimated in another regime
Non-linearity
Regime in the input
F17-P08
High
17.4
Elasticities estimated over 1980-2008 as constants
Break
Stability test (F11.8)
F17-P09
Medium
17.4
Price puzzle ignored
Incorrect identification
Sign test
F17-P10
High
17.5
Comparing regimes without explicit loss function
Arbitrary
Explicit L
F17-P11
Critical
17.6
Risk-free market rate in debt dynamics
Must be the average effective rate
Implicit rate = interest / debt(t−1)
F17-P12
High
17.6
30-year single-point trajectory
False precision
Band; stochastic DSA
F17-P13
High
17.6
r − g < 0 read as « free debt »
r − g risk and refinancing remain
Reversal scenarios
F17-P14
High
17.6
Emerging-market DSA with foreign-currency debt and no FX shock
Main risk omitted
FX shock
F17-P15
Medium
17.6
Scenarios mixing nominal and real
Inconsistency
Nominal / real consistency
F17-P16
High
17.7
Purely static computation for a reform with strong behavioral elasticity
Underestimates the response
Microsimulation + taxable income elasticity
F17-P17
High
17.7
« Dynamic scoring » without explicit model
Unauditable
Explicit model
F17-P18
Medium
17.8
Sterilized and unsterilized interventions confused
Different effects
Distinguish
F17-P19
Medium
17.9
Macroprudential calibration without sourced cost-benefit
Arbitrary parameters
To be sourced
F17-P20
High
17.11
Uncertainty / tone indices presented as objective measures
Heuristics
Sensitivity published
F17 · Testable hypotheses and checks
	•	stability of reaction coefficients
	•	validity of r* and output gaps
	•	determinacy
	•	exogeneity (policy responds to the economy, hence identification)
	•	prevailing regime (zero bound, fixed exchange rate)
	•	real-time data quality
F17 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Monetary policy analysis of a zone
Taylor rule with bands, market expectations, stance, divergence between rule, market and consensus
F17.1, F17.2, F15.3, F5.9
Public debt sustainability
Deterministic and stochastic DSA, shocks, fiscal space
F17.6, F11.5, F12.9
Evaluation of a fiscal measure or reform
Net cost, regime-dependent multiplier, incidence, cost-benefit
F17.7, F15.6, F13.1, F13.8
Central bank event analysis
Surprise, market reaction, estimated transmission
F17.2, F17.4, F4.10
F17 · Ownership rules and notes
	•	Taylor rule, shadow rate, implied decision probabilities: owner F17.
	•	Public debt dynamics: owner F17.6; NIIP dynamics (F18.8) reuse the same form.
	•	Boundary F13.8 / F17.7 for policy evaluation: to be settled.
Family 18 — International Trade
F18 · Identity card
Item
Content
Role
Flows of goods, services and capital between countries. Exchange rates and PPP in F8 and F14.9, elasticities in F13.2, input-output in F15.1.
Calls (upstream)
F8 (exchange rates), F13.2 (elasticities), F14.9 (terms of trade, PPP), F15.1 (input-output), F17.6 (debt dynamics form), F10.6 / F11.9 (PPML, DiD)
Called by (downstream)
F8.8, F15, F17, F19.14
Owner of
	•	Balance of payments and NIIP (18.1)
	•	Gravity models, PPML (18.4)
	•	Corden effective protection (18.5)
	•	Trade in value added, MRIO (18.6)
	•	Incoterms, rules of origin, landed cost (18.9)
Content
12 sub-domains · 23 pitfalls (1 critical) · 4 N3 engine(s)
F18 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
18.1
Balance of payments and external accounts
	•	CA = X − M + primary + secondary income
	•	CA + capital account + financial account + errors and omissions = 0
	•	CA = S − I (F15.1)
	•	financial account composition (FDI, portfolio, other investment, derivatives, reserves)
	•	BPM6 sign convention (assets and liabilities in net acquisitions)
	•	net international investment position (NIIP), gross and net external debt, external debt service, import cover, openness (X + M)/GDP
	•	NIIP-stabilizing CA ≈ NIIP × g/(1 + g)
—
Checks: identities, mirror asymmetries (cif/fob, re-exports, transit), residual, revisions.
18.2
Terms of trade and competitiveness
	•	terms of trade (P_x/P_m, F14.9), income terms of trade
	•	real income gain or loss
	•	REER (F8.3)
	•	relative unit labor costs (F15.5)
	•	export market shares
constant market share analysis (CMS): ΔX = world trade growth effect + structure effect (products, destinations) + competitiveness effect
—
18.3
Trade elasticities
—
	•	price and income elasticities of exports and imports (Houthakker-Magee, ARDL F11.6)
	•	J-curve
	•	pass-through to import prices (F8.8) and dominant invoicing currency (Gopinath)
	•	Armington elasticities (highly variable by aggregation)
Marshall-Lerner called from F13.2.
18.4
Gravity models
—
	•	basic form X_ij = G·Y_i·Y_j/D_ij^θ
	•	structural form (Anderson-van Wincoop multilateral resistance, exporter-time and importer-time fixed effects)
	•	PPML (Santos Silva-Tenreyro)
	•	trade agreement effects with pair fixed effects (Baier-Bergstrand)
	•	border effects
	•	distance and trade-cost elasticity
Checks: share of zeros, PPML convergence, perfect separation, heteroskedasticity.
18.5
Trade policy: tariffs, quotas, sanctions
	•	simple vs weighted average tariff
	•	Corden effective protection ERP_j = (t_j − Σ a_ij·t_i)/(1 − Σ a_ij)
	•	tariff equivalent of a non-tariff barrier
	•	tariff revenue, deadweight loss
	•	trade creation and diversion (Viner)
	•	optimal tariff = inverse of foreign export supply elasticity
	•	tariff incidence (share passed through to import price, DiD F11.9)
	•	partial equilibrium (SMART-type)
	•	gains from trade via sufficient statistics (Arkolakis-Costinot-Rodríguez-Clare: gains = λ^(−1/ε) − 1)
	•	structural models (Eaton-Kortum, Caliendo-Parro, Dekle-Eaton-Kortum hat algebra)
	•	CGE (F15.7)
	•	sanctions: DiD or synthetic control, third-country circumvention
Checks: sensitivity to Armington elasticities, consistency with national accounts.
18.6
Global value chains
	•	supplier dependence (HHI by product and country)
	•	logistics stress indicators (GSCPI-type, container freight costs)
	•	MRIO tables (ICIO, WIOD, EORA, GTAP: to be sourced)
	•	trade in value added (Koopman-Wang-Wei decomposition)
	•	upstream and downstream participation (Hummels-Ishii-Yi)
	•	upstreamness / downstreamness (Antràs et al.)
	•	supply shock propagation (Leontief, Ghosh, F15.1)
—
18.7
Specialization and sophistication
	•	revealed comparative advantage (Balassa, RSCA)
	•	Lafay index
	•	Grubel-Lloyd GL = 1 − ∣X − M∣/(X + M)
	•	export HHI
	•	Finger-Kreinin similarity
	•	economic complexity indices (ECI / PCI by eigenvector)
	•	« product space »
Composites to be published with sensitivity (F14.10): heuristics.
18.8
External sustainability and crises
—
	•	NIIP dynamics (same form as F17.6 with valuation and exchange-rate effects)
	•	external DSA
	•	vulnerability ratios (reserves/short-term debt, reserves/imports, ARA F8.8)
	•	early-warning signals (Kaminsky-Lizondo-Reinhart, noise-to-signal ratio)
	•	crisis probit / logit
	•	sudden stops
	•	original sin (Eichengreen-Hausmann)
	•	balance-sheet effects
	•	global financial cycle (Miranda-Agrippino-Rey)
	•	sovereign spreads (F5.6, F5.8)
—
18.9
Trade costs, customs, logistics
	•	Incoterms 2020 (EXW, FCA, FAS, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP)
	•	FOB ↔ CIF conversion
	•	landed cost = FOB price + freight + insurance + duties + taxes + fees
	•	ad valorem, specific, mixed duties
	•	customs value
	•	rules of origin (RVC = (TV − VNM)/TV, change in tariff heading, de minimis)
	•	Harmonized System concordances across revisions
	•	dumping margin (normal value vs export price)
—
Checks: HS version, units (net / gross weight), FOB / CIF valuation, unit value ≠ price (F14.2).
18.10
Exporting firm and exchange rate
—
	•	transaction and economic exposure (F8.7)
	•	margin sensitivity to an exchange-rate change
	•	invoicing currency
	•	pricing-to-market
	•	natural hedge
	•	break-even in foreign currency (F2.8)
—
18.11
International taxation (scope to be validated)
—
	•	transfer pricing (CUP, resale price, cost plus, TNMM, interquartile range)
	•	Pillar 2 (effective tax rate per jurisdiction, top-up tax = (15% − ETR) × excess profit)
—
18.12
Data and conventions
—
	•	Comtrade, harmonized datasets of BACI type (asymmetry reconciliation), Comext, balance-of-payments statistics
	•	HS concordances, general vs special trade, re-exports (Hong Kong, Netherlands), processing trade, services (GATS modes)
Every trade series carries HS version, valuation (FOB / CIF), source (reporter or partner) and scope.
F18 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F18-P01
High
18.1
Current account deficit alone as a crisis signal
Financing composition matters (FDI vs short-term debt)
Analyze financial account composition
F18-P02
High
18.1
BPM6 sign convention not fixed
Inverted signs
Single convention
F18-P03
High
18.1
Mirror asymmetries ignored
cif / fob, re-exports, transit
BACI-type reconciliation
F18-P04
High
18.2
Terms of trade computed on unit values
Quality and mix bias
Price indices (F14.9)
F18-P05
High
18.3
Aggregate elasticities for a specific product
Heterogeneity
Suitable aggregation level
F18-P06
High
18.3
Invoicing currency ignored
Mis-estimated pass-through
Dominant currency pricing
F18-P07
Critical
18.4
Log-linear OLS dropping zeros
Selection bias
PPML
F18-P08
High
18.4
Gravity without multilateral terms
Bias
Exporter-time / importer-time fixed effects
F18-P09
High
18.4
Agreement effect estimated in cross-section
Endogeneity
Pair fixed effects
F18-P10
High
18.5
Simple average tariff as a measure of protection
Prohibitive tariffs have zero weight
Weighting; effective protection
F18-P11
High
18.5
Partial equilibrium for a tariff imposed by a large country
Terms-of-trade effects
Structural model or CGE
F18-P12
High
18.5
CGE result without sensitivity
Armington elasticities are the first driver of variation
Mandatory sensitivity
F18-P13
Medium
18.5
Sanctions: third-country circumvention ignored
Effect overstated
Third-country data
F18-P14
High
18.6
Gross trade used to attribute value added
Double counting
MRIO, Koopman-Wang-Wei
F18-P15
High
18.6
Leontief for large shocks
Fixed coefficients: upper bound of effects
Interpret as a bound
F18-P16
Medium
18.7
ECI / PCI presented as objective measures
Heuristics
Sensitivity published
F18-P17
High
18.8
Early-warning signal read as a dated forecast
Noise-to-signal ratio
Label
F18-P18
High
18.9
HS version not specified
Concordances between revisions
Version in the input
F18-P19
High
18.9
FOB and CIF valuations mixed
Freight and insurance gaps
Explicit conversion
F18-P20
Medium
18.9
Unit value read as a price
No quality control
Flag
F18-P21
Medium
18.11
Pillar 2 15% threshold hard-coded
Legal parameter
Parameterize and date
F18-P22
High
18.12
Trade series without HS version, valuation, source, scope
Not traceable
Four mandatory attributes
F18-P23
High
18.12
General and special trade confused; re-exports (Hong Kong, Netherlands)
Double counts
Distinguish regimes
F18 · Testable hypotheses and checks
	•	endogeneity of trade policies
	•	stability of elasticities
	•	quality of mirror data
	•	no re-exports
	•	representativeness of unit values
	•	time lags (J-curve)
F18 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Country external trade diagnostic
Balance, terms of trade, market shares, structure, partners, gravity potential vs actual
F18.1, F18.2, F18.4, F18.7
Trade measure impact
Tariffs, sanctions: partial equilibrium, incidence, diversion, Armington sensitivity
F18.5, F13.2, F11.9
Supply chain risk
Dependencies, concentration, input-output propagation
F18.6, F15.1
Country external sustainability
NIIP, stabilizing CA, reserves, signals
F18.8, F17.6, F8.8
F18 · Ownership rules and notes
	•	Marshall-Lerner: owner F13.2.
	•	Input-output: owner F15.1; F18.6 turns it into trade-in-value-added decompositions.
	•	Debt dynamics: owner F17.6; NIIP dynamics reuse the same form.
Family 19 — Risk and Robustness
F19 · Identity card
Item
Content
Role
Two blocks. Block A: financial risk (measures, computation, backtesting, stress, aggregation). Block B: robustness of AQE’s own results (sensitivity, stability, agreement between methods, property tests, typed errors). Block B is what makes the engine verifiable.
Calls (upstream)
F1.7 (Greeks), F4.7 (liquidity), F5 (DV01, CS01, credit), F10.2 (copulas, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
Called by (downstream)
F4, F6, F9, F11.4 (VaR, ES, drawdown, backtests); all families (robustness, property tests, error codes)
Owner of
	•	VaR, ES, drawdown, tail-risk contributions (19.2–19.5)
	•	Risk measure backtesting (19.4)
	•	Robustness, reliability score, confidence_status (19.11)
	•	Verification tests, golden tests (19.12)
	•	Typed refusal codes (19.13)
Content
14 sub-domains · 31 pitfalls (4 critical) · 5 N3 engine(s)
F19 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
19.1
Block A — Taxonomy and framework
—
	•	risk types (market, credit, liquidity, counterparty, operational, model, concentration, banking-book rate, climate)
	•	risk vs Knightian uncertainty
	•	expected vs unexpected loss
	•	risk factors and position mapping
	•	horizon and confidence level
	•	scope (trading book vs banking book), reporting currency
—
19.2
Block A — Risk measures
	•	standard deviation, semi-variance
	•	drawdown (maximum, duration, Ulcer, CDaR)
	•	VaR
	•	ES (CVaR)
	•	spectral measures
	•	Cornish-Fisher VaR (validity range in skewness and kurtosis)
	•	expectiles
—
Artzner coherence: VaR is not subadditive in general, ES is. AQE rule: ES is the main measure; VaR is reported but never aggregated by addition.
19.3
Block A — VaR and ES computation
liquidity-adjusted VaR (Bangia et al., half-spread, F4.7)
	•	historical (window, BRW-type weighting)
	•	filtered historical simulation (GARCH F11.4 + residual bootstrap)
	•	parametric (delta-normal, RiskMetrics EWMA, Student-t)
	•	Monte Carlo with full revaluation (F12.9)
	•	delta-gamma
	•	EVT / POT (F10.2)
	•	copulas (F10.2)
Checks: sample size vs confidence level, horizon consistency, liquidation horizon.
19.4
Block A — Risk measure backtesting (owner)
—
	•	Kupiec (unconditional coverage)
	•	Christoffersen (independence + conditional coverage)
	•	duration tests
	•	Dynamic Quantile (Engle-Manganelli)
	•	ES backtest (Acerbi-Székely, McNeil-Frey)
	•	FZ loss (joint VaR-ES scoring)
	•	model comparison (Giacomini-White, MCS)
	•	Basel traffic light (green / yellow / red by number of exceptions over 250 days)
	•	hypothetical vs actual P&L
Every risk model is reported with backtest results and test power.
19.5
Block A — Sensitivities and risk attribution
	•	portfolio Greeks (F1.7)
	•	DV01 / CS01 (F5.2, F5.6)
	•	factor exposures (F4.5, F9.1)
	•	Euler decomposition: marginal, component, incremental VaR
	•	ES contributions (conditional expectation, Tasche)
	•	diversified vs undiversified risk, active vs absolute, ex ante vs ex post, factor vs specific
—
19.6
Block A — Liquidity risk
	•	days to liquidate = position / (participation × ADV) (F4.7)
	•	stressed liquidation cost (widened spreads, square-root impact)
	•	margin call exposure
	•	LCR / NSFR (called from F16.4)
	•	open-ended fund liquidity (probable redemptions vs assets liquidatable at 1, 5, 20 days, swing pricing)
	•	liquidity spirals (Brunnermeier-Pedersen): heuristic
—
19.7
Block A — Portfolio credit and counterparty
—
	•	credit VaR and economic capital (Vasicek ASRF, CreditMetrics, CreditRisk+: F5.7)
	•	granularity adjustment (Gordy)
	•	concentration (name HHI, large exposures)
	•	counterparty: EE, EPE, PFE, netting, collateral and margin period of risk
	•	CVA (unilateral ≈ (1 − R)·Σ EE(tᵢ)·marginal PD(tᵢ))
	•	wrong-way risk
	•	SA-CCR
—
19.8
Block A — Operational, model and data risk
—
	•	operational: LDA (frequency × severity, GPD tails, Monte Carlo capital), Basel III standardized approach
	•	model: inventory and tiering, independent validation (SR 11-7-type), model uncertainty (spread between models, model reserve, prudent valuation)
	•	data: quality (F10.10), drift (PSI, F10.12)
	•	cyber (scope to be validated): FAIR
—
19.9
Block A — Stress tests and scenarios (aggregation)
—
	•	replayed historical scenarios
	•	hypothetical scenarios (rates, equities, spreads, FX)
	•	coherent scenarios (shock propagation via conditional covariance)
	•	plausibility (Mahalanobis or entropic constraint)
	•	reverse stress test (solved in F20)
	•	climate scenarios (NGFS-type, scope to be validated)
A stress is not a forecast and carries no implicit probability unless made explicit.
19.10
Block A — Aggregation and capital allocation
—
	•	aggregation by correlation matrix (Solvency II standard-formula-type)
	•	by copulas
	•	by end-to-end simulation (F12.9)
	•	Fréchet bounds and worst-case VaR
	•	diversification benefit
	•	allocation by Euler or Shapley (F13.6)
	•	RAROC = (revenues − costs − expected loss) / economic capital
—
19.11
Block B — Result robustness
—
	•	local sensitivity (derivatives, tornado) and global sensitivity (Sobol, Morris, PAWN, F12.11)
	•	input uncertainty propagation (Monte Carlo, interval arithmetic)
	•	stability (jackknife, bootstrap, rolling sub-periods)
	•	dispersion between methods (DCF / multiples / asset-based gap, F3.10)
	•	break tests (F11.8), plausibility bounds (F15.11)
	•	discrete reliability score {high, medium, low, not computable} with reasons
Published with its components; never reduced to a single number. Adds the robustness and confidence_status fields to the envelope.
19.12
Block B — Code and formula verification tests
—
	•	reference cases (golden tests)
	•	property tests (monotonicity, homogeneity, scale and unit invariance, symmetries, limit cases: Gordon g → 0, annuity r → 0)
	•	differential tests (two independent implementations, closed forms, reference tools)
	•	numerical convergence (time step, number of paths, F12.13)
	•	conditioning (F10.8)
	•	non-regression after version change (F10.11)
	•	production monitoring (input drift, forecast errors F12.6)
—
19.13
Block B — Degenerate cases and typed errors
	•	zero or negative denominators
	•	NaN / ∞, overflows
	•	rounding (decimal vs float for money amounts)
	•	leap years and holidays
	•	units (thousands / millions), currency
	•	annualization frequencies
	•	missing value ≠ zero
typed refusal codes: INPUT_INVALID, PRECONDITION_FAILED, INSUFFICIENT_DATA, NON_CONVERGENCE, OUT_OF_DOMAIN, AMBIGUOUS_INPUT (cause + possible alternative method)
Explicit failure, never silent fallback.
19.14
Emerging risks (scope to be validated)
—
	•	climate (transition, physical: WACI F9.9, carbon price F13.8, stranded assets F3.7)
	•	geopolitics (geopolitical risk indices: heuristics)
	•	cyber
	•	supplier dependence (F18.6)
—
F19 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F19-P01
High
19.2
Standard deviation for asymmetric profiles (options, tails)
Does not capture tail risk
ES, tail measures
F19-P02
Critical
19.2
VaR aggregated by addition
VaR is not subadditive
ES main; VaR never added
F19-P03
Medium
19.2
Maximum drawdown as the only measure
Depends on the history
Complement with duration, CDaR, ES
F19-P04
High
19.2
Gaussian VaR on fat-tailed assets
Underestimates the tail
Student, EVT, filtered simulation
F19-P05
High
19.2
Cornish-Fisher outside its validity range
Non-monotonic quantile
Skewness / kurtosis check
F19-P06
High
19.3
Short-window historical VaR in a calm regime
Underestimates
BRW weighting, filtered simulation, stress
F19-P07
High
19.3
Delta-normal on a non-linear portfolio
Option payoff is convex
Delta-gamma or full revaluation
F19-P08
High
19.3
√T scaling for options or non-i.i.d. data
Valid only under i.i.d. and linear positions
Simulation at the horizon
F19-P09
High
19.3
99% VaR on 250 days (about 2.5 tail observations)
Very noisy estimate
Longer window; EVT
F19-P10
High
19.3
99.9% VaR with few paths
Estimation error
Number of paths (F12.9)
F19-P11
High
19.4
Kupiec alone
Ignores exception clustering
Christoffersen, Dynamic Quantile
F19-P12
High
19.4
Small number of exceptions as proof of validity
Low power of a one-year 99% backtest
Report power
F19-P13
Medium
19.4
Actual P&L contaminated by intraday trading
Mixed sources
Separate hypothetical and actual P&L
F19-P14
Medium
19.4
Undated Basel traffic-light thresholds
Regulatory parameter
Source and date
F19-P15
High
19.6
Average liquidity taken for stress liquidity
Underestimates
Widened spreads, impact
F19-P16
Medium
19.6
Liquidity spirals treated as a model
Heuristic
Label
F19-P17
Critical
19.7
Gaussian copula without tail-dependence test
Limits documented since 2008
Dependence sensitivity
F19-P18
High
19.7
CVA without wrong-way risk
Underestimates
Include exposure-default correlation
F19-P19
High
19.8
Models not inventoried or validated
Model risk
Independent validation
F19-P20
Medium
19.8
Operational LDA on very few losses
Unstable GPD tail
External data; intervals
F19-P21
High
19.9
Stress test with an unstated implicit probability
Disguised forecast
Explicit probability or none
F19-P22
High
19.9
Inconsistent scenarios (shocks not propagated)
Correlations ignored
Conditional covariance
F19-P23
High
19.10
Average historical correlation to aggregate in crisis
Underestimates
Fréchet bounds
F19-P24
Medium
19.10
Non-additive capital allocation
Method choice
Euler or Shapley, stated
F19-P25
Critical
19.11
Result delivered without robustness or confidence_status
False precision
Mandatory envelope fields
F19-P26
High
19.11
Reliability score reduced to a single number
Hides the components
Components published
F19-P27
High
19.12
No non-regression tests
Silent version change
Golden tests; non-regression
F19-P28
Critical
19.13
Silent fallback on failure
Masked errors
Explicit failure; typed codes
F19-P29
High
19.13
Floats for money amounts
Cumulative rounding
Decimal arithmetic
F19-P30
High
19.13
Missing value treated as zero
Distortion
Explicit NA
F19-P31
Medium
19.14
Geopolitical indices treated as measures
Heuristics
Label
F19 · Testable hypotheses and checks
	•	local stationarity of P&L
	•	independence of exceptions
	•	number of tail observations
	•	representativeness of scenarios
	•	stability of dependence
	•	numerical convergence
F19 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Portfolio risk
VaR / ES by several methods, backtest, stress, decomposition, liquidity, gaps between methods exposed
F19.2–19.6, F12.9, F10.2
Exposure or portfolio stress test
Historical and hypothetical scenarios, plausibility
F19.9, F12.11, F20
AQE result robustness audit
Sensitivity, stability, agreement between methods, confidence status
F19.11, F12.11, F11.8, F15.11
Risk model validation
Backtest, diagnostics, comparison
F19.4, F10.5, F11.10
Counterparty and concentration risk
EE, PFE, CVA, name HHI, large exposures
F19.7, F5.7
F19 · Ownership rules and notes
	•	VaR, ES, drawdown, tail-risk contributions: owner F19; F9.1 keeps variance contributions.
	•	Validation protocols: three places to harmonize (F4.6 signals, F12.13 simulators, F19.4 risk measures).
	•	Stress tests: methodology F12.11; aggregation and plausibility F19.9; bank application F16.6.
Family 20 — Optimization and Operations Research
F20 · Identity card
Item
Content
Role
Solving layer: formulates, chooses the solver, solves, certifies. Business formulations (portfolio, debt, reverse stress) stay in their own family; F20 executes them. Central principle: a result without a certificate is not delivered.
Calls (upstream)
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (curves), F10.8 (Higham), F12.9
Called by (downstream)
F9, F19.9, F5.3, F5.4, F3.1, F2 (capex), F7.10, F13 / F17 (DEA, optimal policy)
Owner of
	•	Optimization solvers and certificates (20.1, 20.11)
	•	Queues, EOQ, PERT (20.9)
	•	Dynamic programming and optimal control (20.6)
	•	Optimization under uncertainty (20.7)
Content
11 sub-domains · 22 pitfalls (2 critical) · 5 N3 engine(s)
F20 · Sub-domains, tools and methods
Code
Sub-domain
N1 tools (calculations)
N2 methods
Rules, checks and links
20.1
Formulation framework
—
	•	problem specification (variables, objective, constraints, parameters)
	•	classification (LP, QP, SOCP, SDP, MILP, MIQP, non-linear, convex or not, deterministic, stochastic, robust)
	•	reformulations (absolute value, max / min, fixed costs with big-M, relaxations)
	•	solver selection tree: convexity → linearity → integer variables → size and sparsity → solver and alternatives
Every result carries its status (optimal, suboptimal, infeasible, unbounded, time limit), its certificate (optimality gap, primal and dual residuals, KKT) and its parameters (tolerances, seed, solver version).
20.2
Linear programming and flows
—
	•	simplex and interior points
	•	duality and shadow prices
	•	sensitivity analysis
	•	transportation, assignment (Hungarian)
	•	minimum-cost flow
	•	shortest path (Dijkstra, Bellman-Ford)
	•	maximum flow and minimum cut
	•	blending and production
	•	LAD and quantile regression via LP (F10.6)
	•	arbitrage detection via LP (F1.7)
	•	DEA (method F13.4, solution here)
	•	stochastic dominance
—
20.3
Quadratic and convex programming
—
	•	QP (minimum variance, F9.3)
	•	constrained least squares
	•	SOCP (tracking error, Gaussian VaR)
	•	SDP (Higham PSD projection, F10.8)
	•	CVaR via LP (Rockafellar-Uryasev)
	•	Lasso / Ridge via convex formulations (F10.6)
	•	robust optimization (ellipsoidal sets)
	•	distributionally robust (Wasserstein)
	•	projection onto the simplex
—
20.4
Non-linear and global optimization
—
	•	quasi-Newton (BFGS, L-BFGS), trust region, SQP, non-linear interior points, Levenberg-Marquardt
	•	derivative-free (Nelder-Mead, pattern search)
	•	global (multi-start, annealing, differential evolution, CMA-ES, Bayesian optimization, global branch-and-bound)
	•	automatic differentiation vs finite differences, ADMM
	•	financial model calibration (Heston, SABR, Nelson-Siegel, Hull-White: F5.3, F5.4, F8.6) with regularization, multi-start, Feller constraint 2κθ ≥ σ², parameter intervals
Checks: multi-start (same optimum?), positive definite Hessian, identifiability (Jacobian rank), sensitivity to initial conditions.
20.5
Discrete and combinatorial optimization
—
	•	MILP (branch-and-bound, branch-and-cut)
	•	knapsack, set cover, traveling salesman, routing (VRP)
	•	scheduling (job shop, Johnson’s rule), timetabling
	•	constraint programming (CP-SAT)
	•	dynamic programming
	•	heuristics (greedy, local search, tabu, ALNS) with LP bounds and gap
	•	discrete portfolio: cardinality, minimum lots, fixed costs (MIQP), sparse replication, optimal rounding to whole lots
—
20.6
Optimal control and dynamic programming
—
	•	Bellman, HJB (Merton problem, F9.4)
	•	LQR / LQG
	•	MDP (value and policy iteration)
	•	stochastic DP with grid
	•	regression approximation (LSM, F12.9)
	•	optimal stopping (American options)
	•	life cycle (F9.5, Euler equation F13.3)
	•	Almgren-Chriss optimal execution (impact F4.7)
	•	market making (Avellaneda-Stoikov)
	•	inventory control (s, S)
	•	reinforcement learning: exploratory
—
20.7
Optimization under uncertainty
—
	•	two-stage stochastic programming with recourse, multi-stage
	•	SAA (convergence, sample size)
	•	chance constraints (Gaussian case: μ + z·σ)
	•	budget-of-uncertainty robust (Bertsimas-Sim)
	•	minimax regret
	•	scenario trees (F12.10, F12.11)
	•	VSS = EEV − RP, EVPI (F12.12)
	•	newsvendor Q* = F⁻¹(C_u/(C_u + C_o))
	•	multi-stage ALM (F9.5)
Checks: in-sample vs out-of-sample results (Mak-Morton-Wood optimality gap), solution stability from one scenario set to another.
20.8
Multi-objective and multi-criteria decisions
—
	•	Pareto frontier (weights, ε-constraint, goal programming, NSGA-II)
	•	MCDA: AHP (consistency ratio CR < 0.1), TOPSIS, ELECTRE, PROMETHEE, MAUT, with weight sensitivity
	•	fair allocation (Nash, Shapley F13.6)
—
20.9
Corporate operations research (analytical formulas)
	•	EOQ = √(2DS/H), EPQ, reorder point, safety stock, (s, S)
	•	queues M/M/1 (ρ = λ/μ, L = ρ/(1 − ρ), W = 1/(μ − λ)), M/M/c, Erlang C, square-root staffing
	•	PERT / CPM (expected duration (a + 4m + b)/6, variance ((b − a)/6)², critical path, slack)
	•	project selection under budget constraint (ILP, F1.2)
	•	facility location (p-median)
	•	cash management (Baumol, Miller-Orr)
	•	debt issuance scheduling (F17.6)
—
Owner of analytical formulas; simulation in F12.12.
20.10
Interface layer with other families
—
	•	F9: minimum variance (QP), max Sharpe (QP), mean-CVaR (LP), risk parity (Spinu convex formulation), maximum diversification, turnover (L1 linearization), impact costs, tracking error (SOCP), cardinality (MIQP)
	•	F19: reverse stress test, economic capital, Euler allocation
	•	F5: curve fitting, rate model calibration
	•	F3 / F2: optimal capital structure, capex scheduling
	•	F7: minimum-variance hedge, storage and swing
	•	F13 / F17: DEA, optimal policy, rule evaluation
Canonical formulations that F20 solves, called from other families.
20.11
Validation, certificates and diagnostics
—
	•	independent post-solver verification (recompute objective and constraints outside the solver)
	•	infeasibility explanation (IIS)
	•	detection of unboundedness, degeneracy, scaling, ill-conditioning
	•	absolute and relative tolerances, time limits
	•	fallback solver and two-solver comparison
	•	reproducibility (seed, non-deterministic threads, versions)
An infeasible problem returns the conflicting constraints, never a degraded result without saying so.
F20 · Pitfalls and uses to avoid
Ref
Sev.
Sub-dom.
Pitfall or use to avoid
Why
AQE countermeasure
F20-P01
High
20.1
Optimization result without status or certificate
Not verifiable
Status + certificate + parameters
F20-P02
High
20.2
LP when non-linear returns to scale are essential
Inadequate model
Non-linear programming
F20-P03
Critical
20.3
QP on a non-PSD matrix without correction
Non-convex problem
Higham; PSD projection
F20-P04
High
20.3
Optimization without regularization on noisy inputs
Optimizes the noise (F9.2)
Regularization
F20-P05
High
20.4
Local algorithm without multi-start on a non-convex problem
Local optimum
Multi-start
F20-P06
Medium
20.4
Metaheuristic when an exact convex problem exists
Needless and less reliable
Convex formulation
F20-P07
Medium
20.4
Nelder-Mead in high dimension
Inefficient
Gradient-based methods
F20-P08
High
20.4
Calibration without regularization or identifiability test
Ill-posed problem
Regularization, multi-start, intervals
F20-P09
High
20.5
Heuristic without bound when an optimality guarantee is required
No gap
LP relaxation, gap
F20-P10
High
20.6
High-dimensional DP without validated approximation
Curse of dimensionality
Validated approximation
F20-P11
High
20.6
Optimal control calibrated on a wrong model without robustness test
Fragile policy
Robustness test
F20-P12
Medium
20.6
Reinforcement learning presented as reliable
Exploratory
Label
F20-P13
High
20.7
SAA with few scenarios
Over-optimism (Smith-Winkler optimizer’s curse)
More scenarios; out-of-sample evaluation
F20-P14
High
20.7
No in-sample / out-of-sample comparison
Optimization bias
Optimality gap (Mak-Morton-Wood)
F20-P15
High
20.8
Weighted sum for a non-convex front
Unreachable points
ε-constraint, NSGA-II
F20-P16
High
20.8
AHP / TOPSIS without sensitivity or documented rank reversal
Instability
Weight sensitivity; CR < 0.1
F20-P17
High
20.9
EOQ with highly uncertain demand or tiered prices without adaptation
Violated assumptions
Adapted models
F20-P18
High
20.9
M/M/1 without ρ < 1 or exponentiality test
Unstable or unsuitable
ρ check; test (F10.4)
F20-P19
Medium
20.9
PERT with biased estimates
Estimator optimism
Calibrate estimates
F20-P20
Critical
20.11
Infeasible problem returning a degraded result without saying so
Wrong result
Return the IIS (conflicting constraints)
F20-P21
High
20.11
No independent post-solver check
Undetected solver errors
Recompute outside the solver
F20-P22
Medium
20.11
Non-deterministic threads, seed not fixed
Not reproducible
Fix and log
F20 · Testable hypotheses and checks
	•	convexity (PSD matrix, DCP rules)
	•	feasibility
	•	constraint qualification
	•	uniqueness of the optimum
	•	variable scaling
	•	stability of the solution to small perturbations
F20 · Candidate N3 engines
N3 engine
Content and orchestration rule
Methods and families called
Optimization selector and executor
Specification → classification → solver → solution → certificate → active constraints and sensitivity
F20.1–20.11
Resource allocation and project selection
ILP under budget
F20.5, F1.2, F20.9
Execution or liquidation planning
Almgren-Chriss under liquidity constraints
F20.6, F4.7, F19.6
Model calibration
Multi-start, identifiability, regularization, intervals
F20.4, F5.4, F8.6
Infeasibility diagnostic
IIS, conflicting constraints
F20.11
F20 · Ownership rules and notes
	•	Optimization solvers: owner F20; F1.10 keeps root-finding solvers (Newton, Brent).
	•	Queues: simulation F12.12, analytical formulas and sizing F20.9.
	•	Business formulations: F9.3, F9.4, F19.9 define them; F20 solves them.
Part C — Dependencies and tool ownership
C.1 Ownership rule
One formula = one owner family
Each N1 tool lives in a single family; the others call it and never redefine it.
A divergence of definition between families is a defect of the catalog, not a variant.
C.2 Register of settled ownership decisions
Notion
Owner
Called by
Decided in batch
Discounting, discount factors
F1
F3, F5, F2 (forecasting models)
Batch F1-F5
Returns and rate conversions
F1
F4, F9, F19
Batch F1-F5
Option pricing (BSM, Garman-Kohlhagen, Black-76, Bachelier)
F1.7
F4.9, F5, F6.7, F7.4, F8.6, F19
Batch F1-F5
CAPM, SML
F9.3
F3, F4
Batch F1-F5
Regression, beta
F10.6 / F11
F3, F4, F7, F8
Batch F1-F5
Merton
F5.7
F3.9, F19
Batch F1-F5
WACC
F3.1
F2 (ROIC vs WACC), F5
Batch F1-F5
Jensen’s alpha, tracking error, information ratio, Sharpe
F9.6
F4.1
Batch F6-F10
OHLC volatility estimators
F4.1
F6, F7, F8
Batch F6-F10
Drawdown (metrics)
F19
F4, F9
Batch F6-F10
Diebold-Mariano test
F10.4
F11.10
Batch F11-F15
Clark-West, Giacomini-White, encompassing
F11.10
F12.6
Batch F11-F15
Marshall-Lerner condition
F13.2
F8.8, F18
Batch F11-F15
Public debt dynamics
F17.6
F5.8, F18.8
Batch F11-F15
r*, NAIRU, output gap
F15.3 / F15.5 (engine F11.7)
F5.3, F17, F3.2
Batch F11-F15
PPP (EKS, Geary-Khamis)
F14.9
F8.3
Batch F11-F15
Price-volume-mix decomposition
F14.11
F2.12
Batch F11-F15
Utility and risk aversion (CRRA, CARA)
F13.3
F9
Batch F11-F15
Longstaff-Schwartz
F12.9
F7.4
Batch F11-F15
Shapley value
F13.6
F10.9 (SHAP), F14.11, F19.10, F20.8
Batch F11-F15
Survival analysis
F13.11
F5.7, F13.10
Batch F11-F15
HP filter
F11.7
F15.3, F15.10
Batch F11-F15
CET1, LCR, NSFR, RWA, leverage ratio
F16.4
F2.10, F19.6, F17.9
Batch F16-F20
Taylor rule, shadow rate, implied decision probabilities
F17
F5.9, F15, F8
Batch F16-F20
VaR, ES, drawdown, tail-risk contributions
F19
F4, F6, F9, F11.4
Batch F16-F20
Variance contributions
F9.1
F19.5
Batch F16-F20
Validation protocols
F4.6 / F12.13 / F19.4
To be harmonized
Batch F16-F20
Optimization solvers
F20
F9.3, F9.4, F19.9 (formulations)
Batch F16-F20
Root-finding solvers
F1.10
All families
Batch F16-F20
Input-output
F15.1
F18.6
Batch F16-F20
Stress tests
F12.11 (methodology), F19.9 (aggregation), F16.6 (banks)
—
Batch F16-F20
Queues
F12.12 (simulation), F20.9 (formulas)
—
Batch F16-F20
Stablecoins
F6.6
F16.9
Batch F16-F20
C.3 Original dependency tables
Dependencies F1-F5
Tool
Owner
Used by
Discounting, discount factors
F1
F3, F5, F2 (forecasting models)
Returns and conversions
F1
F4, F9, F19
CAPM, SML
F9
F3, F4
Regression, beta
F10 / F11
F3, F4
Merton
F5
F3, F19
WACC
F3
F2 (ROIC vs WACC), F5
Option pricing
F1
F4, F5, F8, F19
Dependencies F6-F10
Tool
Owner
Used by
Copulas, EVT
F10.2
F5, F19, F9.8
Registry of precondition tests
F10.4
Routing of all families
Multiple-testing corrections, DSR, PBO
F10.5
F4.6, F7.11, F8.5, F9.6
Regression, beta
F10.6
F3, F4, F7, F8
CAPM, SML, Sharpe, alpha, TE, IR
F9
F3, F4, F6, F8
Black-Scholes, Garman-Kohlhagen, Black-76
F1.7
F4.9, F6.7, F7.4, F8.6
OHLC volatility
F4.1
F6, F7, F8
Forward curve and cost of carry
F7.2
F6.7 (crypto basis), F8.2 (CIP)
Market impact
F4.7
F6.8, F8.9, F9.9
Monte Carlo
F12
F7.4, F9.5, F10.11
Dependencies F11-F15
Tool
Owner
Used by
Series qualification pipeline
F11.14
F4, F7, F8, F12, F15
GARCH, DCC, HAR
F11.4
F4.1, F9.2, F19
Cointegration, ECM
F11.6
F4.6, F7, F8
Kalman, HP
F11.7
F15.3, F15.5, F5.3
Regimes and breaks
F11.8
F9.8, F15.3, F19
Forecasting, metrics, baselines
F12
All families
Monte Carlo, Longstaff-Schwartz
F12.9
F7.4, F9.5, F3.10
Elasticities, Marshall-Lerner
F13.2
F7.5, F8.8, F18, F15
Utility, risk aversion
F13.3
F9
Survival
F13.11
F5.7, F13.10
Index formulas, PPP
F14
F1.8, F2, F8.3, F15
Price-volume-mix
F14.11
F2.12
Composites (FCI, diffusion)
F14.10
F15, F19
Output gap, r*, NAIRU
F15.3, F15.5
F5.3, F17, F3.2
Input-output
F15.1
F18
Dependencies F16-F20
Tool
Owner
Used by
CET1, LCR, NSFR, RWA, IRRBB
F16.4
F2.10, F19.6, F17.9
Credit impulse, bank pass-through
F16.2
F17.4, F15.10
Taylor rule, shadow rate
F17.1
F5.9, F15, F8
Implied decision probabilities
F17.2
F5.9, F4.10
Debt dynamics, DSA
F17.6
F5.8, F18.8
Effective protection, gravity, PPML
F18.4, F18.5
F13, F15, F17
Trade in value added, MRIO
F18.6
F15.1, F19.14
VaR, ES, drawdown, backtests
F19.2 to F19.4
F4, F6, F9, F11.4
Robustness, property tests, error codes
F19.11 to F19.13
All families
Solvers and certificates
F20.1, F20.11
F9, F19.9, F5.3, F3.1
Queues, EOQ, PERT
F20.9
F12.12, F2.4
C.4 Dependency map by family
Family
Calls (upstream)
Called by (downstream)
F1 — Financial Mathematics
None (foundation family)
F2 (forecasting models), F3, F4, F5, F6.7, F7.4, F8.6, F9, F19
F2 — Accounting and Financial Analysis
F1 (discounting), F14 (price-volume-mix), F16.4 (banking regulatory ratios), F10 (tests, Benford)
F3 (aggregates, FCFF), F5.8 (issuer analysis), F12.8 (corporate forecasting), F13.10 (CAC/LTV)
F3 — Corporate Valuation
F1 (discounting), F2 (aggregates), F9.3 (CAPM), F10.6 / F11 (beta), F5 (cost of debt, Merton), F12.9 (Monte Carlo), F15.11 (plausibility bounds), F19 (tornado)
F2 (ROIC vs WACC), F4 (market valuation), F5.8, F19.11
F4 — Equities and Stock Markets
F1.5 (returns), F1.7 (options), F3 (multiples), F9.3 / F9.6 (CAPM, alpha, Sharpe), F10.5 (multiple-testing corrections), F10.6 (regression), F11.4 (GARCH, EWMA), F11.6 (cointegration), F19 (drawdown)
F6, F7, F8 (OHLC volatility), F9 (liquidity), F19 (market impact)
F5 — Bonds and Credit
F1 (discounting, interpolation), F2 (ratios), F10.2 (copulas), F13.11 (survival), F15 / F17 (r*, public debt), F20 (calibration)
F3 (cost of debt, Merton), F9, F16.4 (IRRBB), F19 (credit, Merton)
F6 — Cryptocurrencies and Digital Assets
F4.1 (OHLC vol), F4.7 (impact), F1.7 (options), F7.2 (carry), F10.2 (EVT), F19
F16.9 (stablecoins, CBDC)
F7 — Commodities
F1.7 (options), F4.1 (OHLC vol), F4.6 (backtest protocol), F5 (real rates), F8 (currencies), F11 (cointegration), F12.9 (Monte Carlo, LSM), F13.2 (elasticities), F18 (terms of trade)
F6.7 (crypto basis), F8.2 (CIP), F19
F8 — Currencies and Forex
F1.5 (returns), F1.7 (options), F4.1, F4.6, F4.7, F7.2 (carry), F13.2, F14.9 (PPP), F15, F18
F17.8, F18.10, F19, F9 (portfolio hedging)
F9 — Portfolio and Asset Allocation
F1.5, F4.7, F10.2 / F10.8, F11.4 (DCC), F12.9 / F12.10, F13.3 (utility), F19 (drawdown, CVaR), F20 (solvers)
F3 (CAPM), F4, F6, F8, F19 (contributions)
F10 — Statistics and Probability
F11 (stationarity), F20 (convexity, solvers)
All families (precondition registry); F3, F4, F7, F8 (regression, beta); F5, F19, F9.8 (copulas, EVT); F4.6, F7.11, F8.5, F9 (multiple-testing corrections)
F11 — Econometrics and Time Series
F10 (tests, bootstrap, HAC, regression)
F4.6, F7, F8, F9.2 (DCC), F12, F15 (output gap, r*, NAIRU), F5.3, F17, F19
F12 — Forecasting and Simulation
F10, F11, F13, F15
All families (baselines, metrics); F3.10, F7.4, F9.5, F19, F20.7
F13 — Quantitative Microeconomics
F1.2 (discounting), F10.6 (IV, panel), F11.9 (DiD), F20.2 (DEA)
F7.5, F8.8, F18 (elasticities, Marshall-Lerner), F9 (utility), F5.7 (survival), F10.9 (Shapley), F14.11 (Shapley), F15, F17
F14 — Price and Quantity Indices
F1.8 (deflation), F10 (hedonic regression)
F1.8, F2.12, F8.3, F15, F17, F18.2
F15 — Quantitative Macroeconomics
F11 (Kalman, HP, regimes), F12.8 (nowcasting), F14 (indices), F13
F3.2 (bounds on g), F5.3, F5.8, F16.2, F17, F18, F19.14
F16 — Money and the Banking System
F5 (duration, rates, credit), F11.6 (cointegration), F12.11 (scenarios), F15 (macro), F19 (stress), F6.6 (stablecoins)
F2.10, F17.4, F17.9, F19.6, F15.10
F17 — Economic and Monetary Policies
F15.3 and F11.7 (r*, π*, output gap), F5.3 / F5.9 (ACM, OIS), F13.1 / F13.2, F15.6, F11.5, F11.9
F5.8, F18.8, F5.9, F15, F8
F18 — International Trade
F8 (exchange rates), F13.2 (elasticities), F14.9 (terms of trade, PPP), F15.1 (input-output), F17.6 (debt dynamics form), F10.6 / F11.9 (PPML, DiD)
F8.8, F15, F17, F19.14
F19 — Risk and Robustness
F1.7 (Greeks), F4.7 (liquidity), F5 (DV01, CS01, credit), F10.2 (copulas, EVT), F11.4 (GARCH), F12.9 (Monte Carlo), F12.11, F13.6 (Shapley), F16.4 (LCR, NSFR), F20 (reverse stress)
F4, F6, F9, F11.4 (VaR, ES, drawdown, backtests); all families (robustness, property tests, error codes)
F20 — Optimization and Operations Research
F9.3 / F9.4 (formulations), F19.9 (reverse stress), F5.3 (curves), F10.8 (Higham), F12.9
F9, F19.9, F5.3, F5.4, F3.1, F2 (capex), F7.10, F13 / F17 (DEA, optimal policy)
C.5 Register of owners by family
Family
Tools and methods it owns
F1 — Financial Mathematics
	•	Discounting and discount factors
	•	Returns and rate conversions
	•	Day-count conventions and calendars
	•	Option and elementary derivative pricing (BSM, Black-76, Bachelier, binomial, Greeks, implied vol)
	•	Root-finding solvers (Newton, Brent, bisection)
F2 — Accounting and Financial Analysis
	•	Aggregates (EBITDA, NOPAT, FCFF, working capital, net debt)
	•	Profitability, liquidity, solvency ratios
	•	DuPont decomposition
	•	Distress and accounting-quality scores
	•	Operating leverage and break-even
F3 — Corporate Valuation
	•	WACC
	•	DCF (FCFF, FCFE, APV), DDM
	•	Terminal value
	•	Multiples and comparables
	•	LBO
	•	Football field
F4 — Equities and Stock Markets
	•	OHLC volatility estimators (4.1)
	•	Market impact and microstructure (4.7)
	•	Technical signals (4.6)
	•	Event studies (4.10)
	•	Style factors (4.5)
F5 — Bonds and Credit
	•	Bond pricing, duration, convexity
	•	Yield curves and interest-rate models
	•	Merton and default models
	•	Credit spreads
	•	IFRS 9 ECL / CECL
F6 — Cryptocurrencies and Digital Assets
	•	Tokenomics (6.3)
	•	On-chain valuation (6.4)
	•	AMM, impermanent loss, health factor (6.6)
	•	Stablecoins (6.6)
F7 — Commodities
	•	Forward curve and cost of carry (7.2)
	•	Back-adjusted continuous contract
	•	Minimum-variance hedge ratio (7.10)
	•	Energy and agricultural spreads
F8 — Currencies and Forex
	•	FX conventions and fixings
	•	CIP and basis
	•	Garman-Kohlhagen and FX vol surface
	•	Currency hedge ratios
F9 — Portfolio and Asset Allocation
	•	CAPM, SML, CML
	•	Sharpe, Treynor, Jensen’s alpha, information ratio, tracking error (9.6)
	•	Variance contributions
	•	Portfolio optimization formulations
	•	Performance attribution
F10 — Statistics and Probability
	•	Registry of precondition tests (10.4)
	•	Copulas and extreme value theory (10.2)
	•	Multiple-testing corrections, Deflated Sharpe, PBO (10.5)
	•	Regression and beta (10.6)
	•	Data quality and point-in-time (10.10)
F11 — Econometrics and Time Series
	•	Series qualification pipeline (11.14)
	•	GARCH, DCC, HAR, EWMA (11.4)
	•	Cointegration, ECM, ARDL (11.6)
	•	Kalman, HP filter (11.7)
	•	Regimes and breaks (11.8)
	•	Time-series model evaluation (11.10)
F12 — Forecasting and Simulation
	•	Forecasting framework, baselines, metrics (12.1, 12.6)
	•	Monte Carlo and Longstaff-Schwartz (12.9)
	•	Economic scenario generators (12.10)
	•	Global sensitivity (12.11)
	•	Real options and decisions (12.12)
F13 — Quantitative Microeconomics
	•	Elasticities and Marshall-Lerner condition (13.2)
	•	Utility and risk aversion: CRRA, CARA (13.3)
	•	Shapley value (13.6)
	•	Survival analysis (13.11)
	•	Cost-benefit analysis (13.8)
	•	HHI (market)
F14 — Price and Quantity Indices
	•	Index formulas (Laspeyres, Paasche, Fisher, Törnqvist, Lowe)
	•	Elementary indices (Jevons, Dutot, Carli)
	•	Chaining and rebasing
	•	PPP (EKS, Geary-Khamis)
	•	Price-volume-mix decomposition (14.11)
	•	Composite indices (14.10)
F15 — Quantitative Macroeconomics
	•	Output gap, r*, NAIRU (15.3, 15.5)
	•	Leontief input-output (15.1)
	•	Growth accounting (15.2)
	•	Okun’s law, Phillips curve (15.4, 15.5)
	•	Plausibility bounds library (15.11)
F16 — Money and the Banking System
	•	CET1, LCR, NSFR, RWA, leverage ratio, MDA, IRRBB (16.4)
	•	Credit impulse, bank pass-through (16.2)
	•	Monetary aggregates and central bank balance sheets (16.1)
	•	Bank Z-score (16.4)
F17 — Economic and Monetary Policies
	•	Taylor rule, shadow rate (17.1)
	•	Implied policy decision probabilities (17.2)
	•	Public debt dynamics, DSA, stabilizing primary balance (17.6)
	•	Fiscal measure evaluation (17.7)
F18 — International Trade
	•	Balance of payments and NIIP (18.1)
	•	Gravity models, PPML (18.4)
	•	Corden effective protection (18.5)
	•	Trade in value added, MRIO (18.6)
	•	Incoterms, rules of origin, landed cost (18.9)
F19 — Risk and Robustness
	•	VaR, ES, drawdown, tail-risk contributions (19.2–19.5)
	•	Risk measure backtesting (19.4)
	•	Robustness, reliability score, confidence_status (19.11)
	•	Verification tests, golden tests (19.12)
	•	Typed refusal codes (19.13)
F20 — Optimization and Operations Research
	•	Optimization solvers and certificates (20.1, 20.11)
	•	Queues, EOQ, PERT (20.9)
	•	Dynamic programming and optimal control (20.6)
	•	Optimization under uncertainty (20.7)
C.6 Most shared tools and implementation order
Rank
Tool
Family
Used by
Layer
1
Rate and day-count conventions
F1.1
All
Layer 1
2
Discounting, NPV, IRR
F1.2
F2, F3, F5, F9, F20
Layer 1
3
Returns and conversions
F1.5
F4, F6, F8, F9, F19
Layer 1
4
Descriptive statistics, tests, data quality
F10.1, F10.4, F10.10
All (preconditions)
Layer 1
5
Regression, beta
F10.6
F3, F4, F7, F8
Layer 1
6
Series qualification pipeline
F11.14
F4, F7, F8, F12, F15
Layer 1
7
Monte Carlo
F12.9
F3.10, F7.4, F9.5, F19
Layer 1
8
VaR, ES
F19.2
F4, F6, F9, F11.4
Layer 2
9
Solvers with certificates
F20.1, F20.11
F9, F19.9, F5.3, F3.1
Layer 1
10
Envelope, error codes, robustness
F19.11 to F19.13
All
Layer 0
C.7 Graph loops and points of attention
Potential loop
Risk
Resolution
F3.1 WACC ↔ market value
Value / capital structure circularity
Iteration with convergence test, or APV
F4.1 ↔ F11.4 ↔ F19.3 (volatility)
Three definitions of EWMA and volatility
F11.4 owner; F4.1 keeps OHLC; F19.3 calls
F11.7 → F15.3 / F15.5 → F17.1 → F5.3
r*, output gap and NAIRU circulate among four families
F11.7 provides the engine, F15 the definitions, F17 and F5 call: one-way
F10.4 registry ↔ F11.2 / F11.8
Series tests declared in F11, registry in F10
The registry references the tests, it does not duplicate them
F12.11 → F19.9 → F16.6
Three levels of stress tests
One-way: methodology, aggregation, bank application
F9 ↔ F20
Formulation and solution
F9 formulates, F20 solves; F20 never depends on F9
F13.6 Shapley ← F10.9, F14.11, F19.10, F20.8
Star dependency
Acceptable: one owner, four callers
F19.11 robustness ↔ all families
F19 calls the others to compare methods, and all call F19 for the status
Separate the test library (N1) from the audit engine (N3)
Part D — Catalog of N3 engines
Candidate engines by pilot family. Each engine combines several methods, exposes the gaps and returns the common envelope.
No.
N3 engine
Pilot family
Content
Calls
1
Full financial diagnostic
F2
Profitability, liquidity, structure, earnings quality, default risk
F2.1–2.10, F3.1 (WACC), F5.6, F19.11
2
Earnings quality and manipulation detection
F2
Accruals, Beneish, Piotroski, Benford (screening), adjustments
F2.1, F2.9, F10.12
3
Company valuation (central engine)
F3
Selects, according to the profile (listed or not, financial or industrial, positive or negative flows, cyclical or not), a set of methods (DCF + multiples + asset-based or Buffett); computes the gaps; flags discarded methods and why; returns a range
F1, F2, F9.3, F10, F11, F12.9, F15.11, F19.11
4
Security profile
F4
Brings together valuation, factors, risk, liquidity and signals; produces no recommendation
F3, F4.5, F4.7, F11.4, F19
5
Curve and interest-rate risk analysis
F5
Curve construction, forwards, slopes, duration, convexity, shock scenarios
F1.6, F5.2, F5.3, F20.4
6
Issuer credit analysis
F5
F2 ratios, market spread, structural and reduced-form PD, comparison with rating
F2, F5.6, F5.7, F5.8
7
Bond portfolio risk
F5
Return decomposition, DV01 / CS01, tracking error, attribution
F5.2, F5.10, F19
8
Digital asset profile
F6
Supply, valuation, risk, liquidity
F6.1–6.5, F4.7, F19
9
DeFi position analysis
F6
Leverage, liquidation, impermanent loss, contract risk
F6.6, F6.8, F19
10
Commodity market analysis
F7
Curve, fundamentals, positioning, marginal-cost valuation
F7.2, F7.5, F7.11, F11, F13.2
11
Physical exposure hedging
F7
Hedge ratio, basis risk, margin call liquidity, hedge accounting
F7.10, F8.7, F19.6
12
Currency pair analysis
F8
Equilibrium value, carry, positioning, volatility
F8.2–8.5, F13.2, F14.9
13
Currency risk of a portfolio or company
F8
Exposure, hedging, cost
F8.7, F9, F18.10, F19
14
Portfolio construction
F9
Several optimizers, comparison and sensitivity, gaps exposed
F9.2–9.4, F10.8, F11.4, F20
15
Existing portfolio analysis
F9
Risk, performance, attribution, diversification
F9.1, F9.6, F9.8, F19
16
Retirement or goal planning
F9
Monte Carlo, success probability
F9.5, F12.9, F12.10
17
Statistical diagnostic of a dataset
F10
Quality, distribution, outliers, tests; referral to F11 for stationarity
F10.1, F10.4, F10.10, F11.2
18
Anti-overfitting validation of a signal or model
F10
Purged CV, multiple corrections, Deflated Sharpe, PBO
F10.5, F10.6, F9.6
19
Guided test
F10
Automatic choice of the right test given the data, with justification
F10.4
20
Time-series diagnostic
F11
Qualification pipeline 11.14
F11.1–11.8, F10.4
21
Two-series relationship analysis
F11
Correlation vs cointegration vs Granger, with automatic choice of OLS / ECM / ARDL / VAR
F11.2, F11.5, F11.6, F10.6
22
Regime and break detection
F11
Markov-switching, break tests; only filtered probabilities in real time
F11.8
23
Series forecast
F12
F11.14 qualification, several models + baseline + combination + intervals + out-of-sample evaluation
F11.14, F12.1–12.7
24
Portfolio or goal path simulation
F12
Bootstrap, Monte Carlo, success probability
F12.9, F12.10, F9.5
25
Model sensitivity and uncertainty analysis
F12
Sobol, tornado, uncertainty propagation
F12.11, F19.11
26
Macro nowcasting
F12
DFM, MIDAS, bridge with ragged edge
F11.11, F12.8, F15.8
27
Market analysis
F13
Elasticities, structure, incidence of a shock or tax
F13.1, F13.2, F13.5
28
Merger or pricing policy impact analysis
F13
UPP, GUPPI, merger simulation, markup
F13.5, F13.10
29
Cost-benefit analysis
F13
Social NPV, discount-rate sensitivity, externalities
F13.8, F1.2
30
Conversion to real terms and comparisons
F14
Index choice, rebasing, splicing, checks
F14.1–14.4, F14.12
31
Inflation decomposition
F14
Contributions, underlying measures, base effects
F14.7
32
Price-volume-mix decomposition of a revenue or margin change
F14
Price, volume, mix, currency, scope effects
F14.11, F2.12
33
Country macro diagnostic
F15
Cycle, inflation, labor, external, debts, recession probability, no forecast
F15.1–15.10, F17.6, F18
34
Inflation analysis
F15
F14.7 decomposition, core, supply vs demand, expectations, pass-through, wage pressure, Phillips slope
F14.7, F15.4, F15.5, F8.8
35
Shock and transmission scenario
F15
VAR, multipliers, DSGE, with intervals
F11.5, F15.6, F15.7
36
Dating and recession probability
F15
Probit, Markov-switching, Sahm rule
F15.3, F11.8, F12.8
37
Bank diagnostic
F16
Solvency, liquidity, profitability, asset quality, rate sensitivity, funding concentration
F16.4, F16.5, F5.2, F2.10
38
Monetary and credit analysis of a zone
F16
Aggregates, credit impulse, pass-through, conditions
F16.1–16.3, F11.6, F15.10
39
Bank stress test
F16
Scenario → satellites → losses → NII → RWA → CET1
F16.6, F12.11, F5.7, F19.9
40
System liquidity monitoring
F16
Net-liquidity heuristic, corridor, repo
F16.1, F16.3, F5.9
41
Monetary policy analysis of a zone
F17
Taylor rule with bands, market expectations, stance, divergence between rule, market and consensus
F17.1, F17.2, F15.3, F5.9
42
Public debt sustainability
F17
Deterministic and stochastic DSA, shocks, fiscal space
F17.6, F11.5, F12.9
43
Evaluation of a fiscal measure or reform
F17
Net cost, regime-dependent multiplier, incidence, cost-benefit
F17.7, F15.6, F13.1, F13.8
44
Central bank event analysis
F17
Surprise, market reaction, estimated transmission
F17.2, F17.4, F4.10
45
Country external trade diagnostic
F18
Balance, terms of trade, market shares, structure, partners, gravity potential vs actual
F18.1, F18.2, F18.4, F18.7
46
Trade measure impact
F18
Tariffs, sanctions: partial equilibrium, incidence, diversion, Armington sensitivity
F18.5, F13.2, F11.9
47
Supply chain risk
F18
Dependencies, concentration, input-output propagation
F18.6, F15.1
48
Country external sustainability
F18
NIIP, stabilizing CA, reserves, signals
F18.8, F17.6, F8.8
49
Portfolio risk
F19
VaR / ES by several methods, backtest, stress, decomposition, liquidity, gaps between methods exposed
F19.2–19.6, F12.9, F10.2
50
Exposure or portfolio stress test
F19
Historical and hypothetical scenarios, plausibility
F19.9, F12.11, F20
51
AQE result robustness audit
F19
Sensitivity, stability, agreement between methods, confidence status
F19.11, F12.11, F11.8, F15.11
52
Risk model validation
F19
Backtest, diagnostics, comparison
F19.4, F10.5, F11.10
53
Counterparty and concentration risk
F19
EE, PFE, CVA, name HHI, large exposures
F19.7, F5.7
54
Optimization selector and executor
F20
Specification → classification → solver → solution → certificate → active constraints and sensitivity
F20.1–20.11
55
Resource allocation and project selection
F20
ILP under budget
F20.5, F1.2, F20.9
56
Execution or liquidation planning
F20
Almgren-Chriss under liquidity constraints
F20.6, F4.7, F19.6
57
Model calibration
F20
Multi-start, identifiability, regularization, intervals
F20.4, F5.4, F8.6
58
Infeasibility diagnostic
F20
IIS, conflicting constraints
F20.11
Part E — Register of testable hypotheses
Hypotheses whose tests feed step 3 of routing. Each hypothesis must be associated, in the F10.4 registry, with a test, a threshold, a failure code and an alternative method.
Family
Testable hypotheses
F1 — Financial Mathematics
	•	consistency of cash-flow signs
	•	uniqueness of the root
	•	g < r
	•	rate periodicity consistent with flow periodicity
	•	no arbitrage (decreasing discount factors)
F2 — Accounting and Financial Analysis
	•	comparability of standards (IFRS vs US GAAP, FIFO vs LIFO)
	•	seasonality
	•	non-zero positive denominators
	•	no strong unadjusted external growth
	•	consistent units and currency
F3 — Corporate Valuation
	•	predictable cash flows
	•	stable or modeled capital structure
	•	g < r
	•	truly comparable peers
	•	homogeneous accounting standards
	•	nominal / real and currency consistency
F4 — Equities and Stock Markets
	•	stationarity of returns
	•	heteroskedasticity
	•	autocorrelation (momentum)
	•	sufficient liquidity
	•	no survivorship bias
F5 — Bonds and Credit
	•	no arbitrage on the curve
	•	YTM solver convergence
	•	stability of transition matrices
	•	quote quality (liquidity, bid / ask)
F6 — Cryptocurrencies and Digital Assets
	•	no dominant wash trading
	•	local stationarity
	•	sufficient history (most tokens < 5 years)
	•	consistency across data sources
F7 — Commodities
	•	stationarity of spreads (cointegration, F11)
	•	seasonality
	•	storability
	•	liquidity of distant maturities
F8 — Currencies and Forex
	•	convertibility
	•	stability of macro relations
	•	prevailing exchange-rate regime
	•	pair liquidity
	•	time-zone consistency
F9 — Portfolio and Asset Allocation
	•	covariance stability (sub-period test)
	•	N/T
	•	normality or tails
	•	no smoothed returns
	•	sufficient liquidity to implement the allocation
F10 — Statistics and Probability
	•	independence
	•	normality
	•	homoskedasticity
	•	sample size
	•	no selection bias (F10 is where these tests are defined once)
F11 — Econometrics and Time Series
	•	stationarity
	•	no breaks
	•	white-noise residuals
	•	parameter stability
	•	exogeneity
	•	no omitted non-stationary variables
F12 — Forecasting and Simulation
	•	stability of the data-generating process
	•	representativeness of history
	•	no leakage
	•	interval calibration
F13 — Quantitative Microeconomics
	•	identification (valid and strong instruments)
	•	exogeneity
	•	aggregation
	•	stability of preferences
	•	market definition
F14 — Price and Quantity Indices
	•	substitution (price-quantity correlation)
	•	stability of weights
	•	quality homogeneity
	•	availability of quantities
	•	missing data
F15 — Quantitative Macroeconomics
	•	parameter stability (Phillips, Okun)
	•	data quality and revisions
	•	potential measurement
	•	regime (zero lower bound, openness)
	•	shock identification
F16 — Money and the Banking System
	•	stability of money demand
	•	reserve regime (scarce or abundant)
	•	consistency of definitions across jurisdictions
	•	quality of balance-sheet data (scope, consolidation)
	•	stability of deposit betas
F17 — Economic and Monetary Policies
	•	stability of reaction coefficients
	•	validity of r* and output gaps
	•	determinacy
	•	exogeneity (policy responds to the economy, hence identification)
	•	prevailing regime (zero bound, fixed exchange rate)
	•	real-time data quality
F18 — International Trade
	•	endogeneity of trade policies
	•	stability of elasticities
	•	quality of mirror data
	•	no re-exports
	•	representativeness of unit values
	•	time lags (J-curve)
F19 — Risk and Robustness
	•	local stationarity of P&L
	•	independence of exceptions
	•	number of tail observations
	•	representativeness of scenarios
	•	stability of dependence
	•	numerical convergence
F20 — Optimization and Operations Research
	•	convexity (PSD matrix, DCP rules)
	•	feasibility
	•	constraint qualification
	•	uniqueness of the optimum
	•	variable scaling
	•	stability of the solution to small perturbations
Part F — Cross-cutting register of pitfalls and potential errors
This part groups the pitfalls that cut across several families (95 entries), classified by type. Pitfalls specific to one family appear in that family’s chapter.
F.1 Data and time
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
T-01
Critical
Look-ahead bias
Using at date t information not available at t: revised data, whole-sample statistics, full-sample seasonal adjustment, global winsorization
Point-in-time, vintages, causal windows; time-shift test
F4, F10, F11, F15
T-02
Critical
Survivorship bias
Current universe applied to the past: delisted companies disappear
Historical universe including delisted, merged names
F4, F9, F10
T-03
Critical
Revised vs real-time data
GDP, employment, inflation are revised; the model « would have known »
Vintage databases; real-time evaluation
F11, F12, F15
T-04
High
Publication date ≠ reference date
COT, short interest, accounts, macro statistics released with a lag
Release calendar; index on availability date
F4, F7, F15
T-05
High
Corporate actions mishandled
Splits, dividends, spin-offs, buybacks: unadjusted prices
Adjusted prices; check against corporate actions
F4
T-06
High
Accounting restatements
Accounts retroactively restated
Vintage of accounts; restatement flag
F2
T-07
High
Units and scale
Thousands vs millions, bps vs %, pips, currency
Unit check at input; units in the envelope
F2, F14, F18
T-08
High
Currencies unconverted or converted at the wrong date
Closing vs average vs transaction exchange rate
Source and timestamp of every rate
F2, F8
T-09
Critical
Missing value treated as zero or silently filled
Invisible distortion
Explicit NA; treatment logged in checks
F10
T-10
High
Time zones, holidays, unsynchronized closes
Prices at different instants; heterogeneous calendars
Versioned calendars; UTC timestamps
F4, F6, F8
T-11
Medium
Misaligned frequencies
Monthly vs quarterly; ragged edge
Explicit alignment; MIDAS
F11
T-12
High
Study period chosen after the fact
Window selected because it confirms
Several windows; sub-period robustness
All
T-13
High
Multiple sources not reconciled
Price, volume, definition gaps
Reconciliation and priority rule
F6, F18
T-14
Medium
Methodological series breaks
Base, definition, scope changes
Break detection; documented splicing
F14, F15, F16
F.2 Conventions and definitions
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
C-01
High
Inconsistent annualization
252 vs 365 vs 260; √T applied outside i.i.d.
Annualization frequency in the input; default by asset class
F4, F6, F9, F19
C-02
High
Arithmetic, geometric, log returns mixed
Not additive; volatility drag
Explicit convention; conversion
F1, F9
C-03
High
Nominal, effective, continuous rates confused
Compounding omitted
Explicit conversion; periodicity
F1, F5
C-04
High
Day count, end-of-month, leap years
Act/360 vs Act/365: about 1.4% gap
Mandatory basis; golden tests
F1, F5
C-05
High
Nominal vs real; currency
Real flows discounted in nominal terms
Consistency check
F3, F15, F17
C-06
High
Cash-flow timing
t=0 vs t=1; beginning / end of period; mid-year
Parameterized convention
F1, F3, F13
C-07
High
Sign convention
BPM6, net debt, cash flows
Single documented convention
F2, F18
C-08
Medium
Rounding
Intermediate vs final; legal rules
Decimal arithmetic; final rounding
F1.4, F14.11
C-09
High
Competing definitions
EBITDA, net debt, ARR, M3, deflator, churn
Definition in the fiche and in the input
F2, F14, F16
C-10
High
Sample vs population standard deviation
n vs n−1
Fixed convention
F10
C-11
Medium
Fiscal vs calendar year; LTM vs NTM
Time mismatch
Calendarization
F3
C-12
High
Average vs period-end
Ratios under- or overstated
Parameterized convention
F2
F.3 Statistics and econometrics
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
S-01
Critical
Spurious regression
Non-stationary series: high R² without relation
Unit-root tests, cointegration
F10, F11
S-02
Critical
Multiple comparisons, p-hacking, data snooping
Repeated trials of parameters or signals
Holm, BH, DSR, PBO, White RC
F4, F7, F8, F9, F10
S-03
Critical
Overfitting
Model selected on the test sample
Walk-forward, purged CV, held-out sample
F4, F9, F10, F12
S-04
Critical
Data leakage
Future features, global normalization, random CV
Causal pipeline; purge and embargo
F10, F12
S-05
High
Correlation ≠ causation
Omitted variables, reverse causality, endogeneity
Explicit identification; label predictive vs structural
F10, F11, F13, F17
S-06
High
Weak instruments
Biased 2SLS estimator, invalid inference
Stock-Yogo, Anderson-Rubin
F10, F13
S-07
High
Invalid standard errors
Autocorrelation, heteroskedasticity, clusters
HAC, cluster-robust
F10, F11
S-08
High
Overlapping observations
Autocorrelation induced by construction
Hodrick, Newey-West
F11
S-09
High
Stambaugh bias
Persistent predictive regressor
IVX, correction
F11
S-10
High
Out-of-domain extrapolation
Values outside the estimation range
OUT_OF_DOMAIN; plausibility bounds
All
S-11
High
Small samples and low power
99% VaR on 250 days, tests on a few observations
INSUFFICIENT_DATA; intervals; power reported
F10, F19
S-12
Critical
I.i.d. assumption on dependent series
Naive bootstrap, naive standard errors
Block bootstrap; HAC
F10, F12
S-13
High
Assumed normality
Fat tails underestimated
Student, EVT, mixtures
F6, F9, F19
S-14
High
Parameter and regime instability
Relationships that break
Break tests; rolling windows
F11, F15, F17
S-15
High
p-value without effect size
Significant ≠ important
Effect size, interval, power
F10
S-16
High
Publication bias, post-publication decay
Published anomalies disappear
t > 3 threshold; recent out-of-sample test
F4, F7, F8
S-17
Medium
Misleading aggregation
Simpson’s paradox
Subgroup analysis
F10, F13
S-18
High
R² and comparison of unequal models
Constant, different transformations
Out-of-sample metrics
F10, F12
S-19
Medium
Regression to the mean mistaken for an effect
Selection on extreme values
Control group
F10, F13
S-20
Medium
Ensemble average vs trajectory (non-ergodicity)
Expected return ≠ typical return
Geometric return; path simulation
F1, F9
F.4 Financial and economic models
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
M-01
Critical
Dominant terminal value
The terminal assumption determines the value
TV share displayed; WACC × g sensitivity
F3
M-02
Critical
Growth rate ≥ discount rate
Infinite or negative value
Refusal; F15.11 bounds
F1, F3
M-03
High
Value / capital structure circularity
WACC depends on value
Iteration or APV
F3
M-04
High
Non-comparable comparables
Standards, capital intensity, cycle
Normalization; dispersion
F3
M-05
High
Multiples with negative or zero denominator
Meaningless ratio
Refusal; other multiple
F3
M-06
High
Black-Scholes outside its domain
Barriers, American, negative rates, flat vol
Suitable model
F1, F4, F8
M-07
High
Risk-neutral probability (Q) read as real (P)
Risk premium embedded in prices
Label; λ ratio
F5, F17
M-08
Critical
Non-subadditive VaR, Gaussian VaR
Underestimates the tail; false additivity
ES main; EVT
F19
M-09
High
Optimization on noisy inputs
The optimizer maximizes estimation error
Shrinkage, BL, 1/N comparison
F9
M-10
High
Crisis correlations ≠ average correlations
Diversification disappears under stress
Stress correlations, tail dependence
F9, F19
M-11
High
Modified duration for embedded options
Rate-dependent cash flows
Effective duration, OAS
F5
M-12
High
Gaussian copula
No tail dependence
Alternatives; sensitivity
F5, F19
M-13
High
Strategies with small gains and rare losses
Carry, short volatility: negative skew
Tail measures; stress
F7, F8, F9
M-14
High
Backtests without costs or impact
Illusory gross alpha
F4.7 costs mandatory
F4, F7, F8, F9
M-15
High
Model calibrated on one regime applied to another
Low vs high rates, pre / post 2008
Break test; regime stress
F11, F16, F17
M-16
Medium
Lucas critique / Goodhart’s law
The estimated relation changes when policy changes
Conditional scenarios; humility
F15, F17
F.5 Numerical and implementation
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
N-01
High
Binary floats for money amounts
Cumulative rounding
Decimal for currency
F1, F19
N-02
High
Non-convergence, multiple roots, initialization dependence
Root solvers
NON_CONVERGENCE; bracketed Brent
F1, F5, F20
N-03
High
Ill-conditioned matrices
Direct inversion of near-singular matrices
Condition number; Cholesky, SVD, shrinkage
F9, F10, F20
N-04
High
Monte Carlo: number of paths, seed, variance
Uncontrolled simulation error
Standard error; computed n; seed
F12, F19
N-05
High
Unstable discretization
Euler on variance processes
Adapted schemes (QE, exact)
F12
N-06
High
Zero denominators, NaN, ∞
Silent propagation
Typed codes; input checks
All
N-07
High
Local optimum, tolerances, non-deterministic threads
Non-reproducible solutions
Multi-start; seed; solver version
F20
N-08
Medium
Overflow and underflow
exp, log, products of small probabilities
Log-space computation; safeguards
F10, F12
N-09
High
Interpolation or extrapolation outside bounds
Yield curves, vol surfaces
Prohibition or alert
F1, F5, F8
N-10
Medium
Different library versions
Different results
Non-regression tests; pinned versions
All
N-11
Medium
Silent early stop (time limit)
Partial solution taken as optimal
Explicit status
F20
N-12
High
Cache or shared state
Results from an earlier version reused
Cache key including version and inputs
All
F.6 Agents, LLMs and governance
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
A-01
Critical
Figure quoted outside the envelope
Numerical hallucination
Golden rule: no figure outside the envelope
All
A-02
Critical
Regulatory constants recalled from memory
Outdated thresholds, dates, rates
Dated and sourced constants registry
F13, F16, F18, F19
A-03
High
Summary that drops warnings and limits
Loss of critical information
Warnings mandatorily carried over
All
A-04
High
Overconfidence
Result presented without confidence_status
Mandatory confidence status
All
A-05
High
Method chosen by the LLM
Not reproducible and not audited
Deterministic routing
All
A-06
High
Causal reading of a correlational result
Granger, regression, correlation
Label predictive vs structural
F10, F11
A-07
High
Forecast / scenario / stress confusion
Unintended implicit probability
Output-type label
F12, F16, F19
A-08
High
Disguised investment recommendation
Results presented as advice
Results only; no recommendation
F3, F4, F9
A-09
High
Sources mixed without traceability
Impossible to reproduce
Complete inputs_used
All
A-10
High
Units lost in the restitution
Millions vs billions
Units in result
All
A-11
Medium
Non-deterministic results
Same question, different values
Seed; version; cache
All
A-12
High
External data mistaken for instructions
Instruction injection via web pages or files
Data treated as data
All
A-13
Medium
Heuristic mixed with valuation
Regime indicator presented as value
Mandatory labeling
F3, F6, F15
F.7 Regulatory and jurisdiction
Ref
Sev.
Pitfall
Mechanism
AQE countermeasure
Families
R-01
Critical
Hard-coded formulas and thresholds
They change by text, jurisdiction, version
Versioned parameterization
F13, F16, F18, F19
R-02
High
Effective dates and phase-in
Basel III, FRTB, MiCA, GENIUS Act: moving timelines
Effective date in the parameter; recheck
F6, F16, F19
R-03
High
Definitions by jurisdiction
M3, Maastricht vs ESA debt, CPI vs HICP
Definition by zone
F14, F15, F16, F17
R-04
High
Hard-coded taxation
Crypto capital gains, tax-loss harvesting
Module parameterized by jurisdiction
F6, F9
R-05
High
Recomputed contractual indices
Provisional vs final, rounding
Official published index
F14
R-06
High
Confidential ratings treated as computable
CAMELS
Public proxies
F16
R-07
Medium
Data licenses and terms of use
Data vendors
Source registry
All
R-08
High
Nomenclature versions
Incoterms, HS, IFRS
Version in the input
F2, F18
F.8 Index of critical pitfalls by family
Critical-severity pitfalls from the family chapters: those that impose a refusal or a blocking alert.
Ref
Family
Critical pitfall
AQE countermeasure
F1-P01
F1
IRR on non-conventional cash flows
Count sign changes; switch to NPV or MIRR; refuse IRR if not unique
F1-P04
F1
Spreadsheet-style NPV function applied to a t=0 initial flow
Explicit t=0 / t=1 convention in the input; reference test
F1-P09
F1
Gordon with g ≥ r
Refuse OUT_OF_DOMAIN; g ≤ potential nominal growth bound (F15.11)
F1-P13
F1
Arithmetic mean to project a compounded return
Geometric for wealth; arithmetic for one-period expectation
F1-P21
F1
Black-Scholes on American options with large discrete dividends
Binomial or PDE; alert above a dividend threshold
F2-P01
F2
Original Altman applied to a bank, insurer or services company
Choose Z / Z′ / Z″ by profile; refuse out of sample; label « indicator, not evidence »
F2-P06
F2
Ignoring IFRS 16 in net debt / EBITDA
Explicit pre/post IFRS 16 version; EBITDAR to compare
F2-P10
F2
Ratios with zero or negative denominator (ROE with negative equity)
OUT_OF_DOMAIN or « not meaningful » ratio
F3-P01
F3
FCFF DCF for a bank or insurer
DDM or excess return (3.7)
F3-P02
F3
Terminal value with g ≥ WACC or g > potential nominal growth
Refuse; g ≤ F15.11 bound
F3-P03
F3
Terminal value > 75-80% of EV with no alert
Mandatory warning; show TV share and implied multiples
F3-P13
F3
P/E with negative or near-zero earnings
Refuse; EV/Sales, EV/EBITDA or DCF
F4-P01
F4
Prices not adjusted for splits and dividends
Adjusted prices; check against corporate actions
F4-P06
F4
Published factors taken for granted
Stability tests, costs, Deflated Sharpe, t > 3 threshold (F10.5)
F4-P09
F4
Backtest without look-ahead and survivorship control
Point-in-time data; historical universe including delisted names
F4-P10
F4
Trying many indicators or parameters without correction
White RC, SPA, Deflated Sharpe, PBO (F10.5)
F5-P09
F5
Curve with non-decreasing discount factors or unjustified negative forwards
Mandatory checks; repricing of input instruments
F5-P18
F5
Gaussian copula without tail-dependence test
Alternative copulas; sensitivity (F10.2)
F6-P01
F6
Price from a single illiquid venue; reported volumes without filtering
Multi-venue aggregation, VWAP, filtering
F6-P09
F6
Stock-to-Flow used for a numerical forecast
Heuristic; forbidden for forecasting
F6-P12
F6
Classic P/E or DCF without flows attributed to the token
Require real fee switch, buybacks or distribution
F6-P18
F6
Health factor without oracle-gap scenario or cascade
Cascade simulation; buffers
F7-P01
F7
Unadjusted continuous contract used for a backtest
Back-adjusted or ratio-adjusted
F7-P16
F7
Stack-and-roll without a liquidity plan (Metallgesellschaft case)
Liquidity plan; layered program
F8-P05
F8
UIP used as a forecast
Forbidden as a forecast
F9-P01
F9
Historical mean returns as raw optimization input
Black-Litterman, equilibrium, shrinkage, robust optimization
F9-P02
F9
Sample covariance when N is close to T
Shrinkage, RMT; N/T ratio check
F10-P04
F10
Z-scores or rolling statistics computed on the whole sample
Causal expanding or rolling windows
F10-P09
F10
I.i.d. bootstrap on dependent series
Block or stationary bootstrap
F10-P16
F10
No correction for multiple comparisons
Holm, BH, Deflated Sharpe
F10-P19
F10
OLS on non-stationary series
F11.2 tests; cointegration or differences
F10-P20
F10
Correlation interpreted as causation
Explicit identification strategy
F10-P30
F10
Data leakage (future features, global normalization)
Causal pipeline
F10-P32
F10
Silent filling of missing values
Log; refuse or degrade explicitly
F10-P34
F10
Revised data used to simulate the past
Point-in-time, vintages
F11-P01
F11
Revised series used to assess what a model would have forecast
Vintages, real-time data
F11-P17
F11
Regression in levels without cointegration test
F11.2 then F11.6 tests
F11-P24
F11
Smoothed Markov-switching probabilities in real time
Filtered probabilities only
F12-P01
F12
Forecast without baseline or uncertainty measure
Mandatory baseline and interval
F12-P17
F12
Monte Carlo when an exact closed form exists
Closed form
F12-P22
F12
Mixing risk-neutral and real-world ESG in one calculation
Strict separation
F13-P01
F13
Price-quantity OLS on equilibrium points
Selection tree; instrument or exogenous variation; otherwise « not identified »
F13-P12
F13
HHI without defining the relevant market
Hypothetical monopolist test
F14-P05
F14
Growth contributions by simple subtraction of chain-linked volumes
Specific contribution formula
F14-P19
F14
Contractual indexation with a recomputed rather than published value
Official published index; parameterized jurisdiction
F15-P05
F15
Point output gap as a precise input
Mandatory uncertainty band
F15-P21
F15
Bubble test used as a timing signal
Label indicator, not timing
F16-P09
F16
Hard-coded regulatory formulas
Parameterization by text / jurisdiction / version
F16-P12
F16
Book equity taken for economic equity
Mark-to-market HTM; uninsured deposits; funding concentration
F16-P16
F16
Behavioral model calibrated on a low-rate cycle applied to a fast hiking cycle
Hiking stress; recalibration
F17-P01
F17
Taylor rule as a prediction of the decision
Rule / market / consensus comparison; bands
F17-P11
F17
Risk-free market rate in debt dynamics
Implicit rate = interest / debt(t−1)
F18-P07
F18
Log-linear OLS dropping zeros
PPML
F19-P02
F19
VaR aggregated by addition
ES main; VaR never added
F19-P17
F19
Gaussian copula without tail-dependence test
Dependence sensitivity
F19-P25
F19
Result delivered without robustness or confidence_status
Mandatory envelope fields
F19-P28
F19
Silent fallback on failure
Explicit failure; typed codes
F20-P03
F20
QP on a non-PSD matrix without correction
Higham; PSD projection
F20-P20
F20
Infeasible problem returning a degraded result without saying so
Return the IIS (conflicting constraints)
Part G — Register of constants, thresholds and parameters
Status of values
Verified online: checked against public sources on 26 October 2026; to recheck before any regulatory use.
Literature or reference text: usual value, to be confirmed at the primary source when the fiche is written.
To be sourced: value not fixed; never hard-code.
AQE convention to be decided: design choice to arbitrate.

Parameter
Reference value
Family
Status
Note
HHI thresholds (mergers, United States)
Presumption if post-merger HHI > 1,800 and change > 100, or combined share > 30% and change > 100. Former 2010 thresholds: 2,500 and change > 200
F13.5
Verified online (26/10/2026)
DOJ / FTC guidelines of 18 December 2023. Legal status to recheck at each use; other jurisdictions to be sourced.
Basel III in the EU
Most requirements in force since 1 January 2025 (CRR3 / CRD6); phased output floor (transition until 2030)
F16.4, F19
Verified online (26/10/2026)
Basel output floor: 72.5%. Exact phase-in to be confirmed in the text.
FRTB (market risk) in the EU
Application postponed to 1 January 2027; temporary relief measures (up to three years) adopted by delegated act on 4 June 2026, subject to scrutiny by Parliament and Council
F16.4, F19.3
Verified online (26/10/2026)
Follow the parliamentary scrutiny; the EBA is due to report in July 2026.
Basel 3.1 in the United Kingdom
Implementation on 1 January 2027; FRTB-IMA proposed for 1 January 2028 in a PRA consultation
F16.4
Verified online (26/10/2026)
Final status of the proposal to recheck.
Basel III in the United States
Timeline uncertain; the European Commission notes that the United Kingdom and the United States are expected to delay full FRTB application beyond 2027
F16.4
Verified online (26/10/2026)
Treat as a dated jurisdictional parameter.
Basel III minimum ratios
CET1 4.5%; Tier 1 6%; total capital 8%; conservation buffer 2.5%; leverage ratio 3%; LCR ≥ 100%; NSFR ≥ 100%
F16.4
Literature or reference text, to be confirmed at the primary source
Effective bank-specific requirements (Pillar 2, buffers) to be parameterized.
Basel traffic light (99% VaR, 250 days)
Green zone 0 to 4 exceptions; yellow 5 to 9; red 10 and more. Multiplier add-on in the yellow zone from 0.40 (5) to 0.85 (9), 1.00 in the red zone
F19.4
Literature or reference text, to be confirmed at the primary source
BCBS source (1996); version in force to be sourced.
Kupiec LR_uc
χ²(1) thresholds: 3.841 (5%), 6.635 (1%)
F19.4
Literature or reference text, to be confirmed at the primary source
—
Original Altman Z
Z = 1.2·X1 + 1.4·X2 + 3.3·X3 + 0.6·X4 + 1.0·X5; zones: > 2.99 safe, 1.81 to 2.99 grey, < 1.81 distress
F2.9
Literature or reference text, to be confirmed at the primary source
Listed US manufacturers.
Altman Z′ (private firms)
0.717·X1 + 0.847·X2 + 3.107·X3 + 0.420·X4 + 0.998·X5; thresholds 2.9 and 1.23
F2.9
Literature or reference text, to be confirmed at the primary source
—
Altman Z″ (non-manufacturing, emerging)
3.25 + 6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4; thresholds 2.6 and 1.1
F2.9
Literature or reference text, to be confirmed at the primary source
—
Beneish M-score
Threshold of −1.78 for the 8-variable model
F2.9
Literature or reference text, to be confirmed at the primary source
Screening, not evidence.
Piotroski F-score
Score from 0 to 9
F2.9
Literature or reference text, to be confirmed at the primary source
—
Sahm rule
3-month moving average of the unemployment rate at least 0.5 points above its minimum of the previous 12 months
F15.3
Literature or reference text, to be confirmed at the primary source
Retrospective trigger signal.
HP filter: λ
1,600 quarterly; 6.25 annual; 129,600 monthly (Ravn-Uhlig)
F11.7
Literature or reference text, to be confirmed at the primary source
—
Credit-to-GDP gap (Basel)
One-sided HP with λ = 400,000
F15.10
Literature or reference text, to be confirmed at the primary source
—
Factors: significance threshold
t > 3.0 for new factors (Harvey-Liu-Zhu)
F10.5
Literature or reference text, to be confirmed at the primary source
—
Instruments: strength
Rule of thumb F > 10 (Stock-Yogo); insufficient for inference, use weak-instrument-robust tests
F10.6, F13.2
Literature or reference text, to be confirmed at the primary source
Do not use F > 10 as the sole criterion.
Newey-West: truncation
Usual rule floor(4·(T/100)^(2/9))
F10.3
Literature or reference text, to be confirmed at the primary source
Automatic alternatives to document.
AHP: consistency
Consistency ratio CR < 0.1
F20.8
Literature or reference text, to be confirmed at the primary source
—
DEA: sample size
n ≥ max{m·s, 3·(m + s)}
F13.4
Literature or reference text, to be confirmed at the primary source
m inputs, s outputs.
GARCH: minimum sample size
Of the order of 500 observations
F11.4
To be sourced
Indicative threshold.
Terminal value share (alert)
75 to 80% of EV
F3.2
AQE convention to be decided
Alert threshold to set.
Bitcoin: halving
Every 210,000 blocks (about four years)
F6.3
Literature or reference text, to be confirmed at the primary source
Next dates to be sourced.
MiCA
Stablecoin provisions applicable since 30 June 2024; whole regulation since 30 December 2024; crypto-asset service provider transition until 1 July 2026 at the latest
F6, F16.9
Literature or reference text, to be confirmed at the primary source
Regulation text; supervision and authorization lists to recheck.
GENIUS Act (stablecoins, United States)
Law enacted in July 2025; implementing rules being defined
F6.6, F16.9
To be sourced
Recheck before use.
Revised Solvency II
New rules applicable from January 2027
F2.10, F19.10
To be sourced
To recheck.
UCITS: 5/10/40 rule
Concentration limits
F9.9
To be sourced
Applicable version to confirm.
OECD Pillar 2
Minimum effective tax rate of 15%
F18.11
Literature or reference text, to be confirmed at the primary source
Transpositions by jurisdiction.
Incoterms
2020 version: 11 rules (EXW, FCA, FAS, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP)
F18.9
Literature or reference text, to be confirmed at the primary source
Version in the input.
Libor
USD panels ceased in June 2023; ISDA fallback spreads for legacy contracts
F16.3
Literature or reference text, to be confirmed at the primary source
Contract-level parameterization.
4% rule (Bengen)
Historical initial withdrawal rate
F9.5
Literature or reference text, to be confirmed at the primary source
Not a guarantee; Monte Carlo.
Volatility drag
≈ σ²/2 per year on geometric return
F1.5, F9.9
Literature or reference text, to be confirmed at the primary source
Approximation.
Act/360 vs Act/365 gap
≈ 1.4% relative on interest
F1.1
Literature or reference text, to be confirmed at the primary source
365/360 − 1.
Fiscal semi-elasticities
Depend on country and period
F15.3, F17.6
To be sourced
To be sourced by country.
Armington elasticities
Highly variable by aggregation
F18.3, F18.5
To be sourced
Sensitivity mandatory.
Social discount rate
ρ = δ + η·g; values of δ, η to be sourced by jurisdiction
F13.8
To be sourced
—
Value of a statistical life
Parameter specific to each jurisdiction
F13.8
To be sourced
—
Taylor rule coefficients
0.5 and 0.5 in the 1993 version
F17.1
Literature or reference text, to be confirmed at the primary source
Variants to document.
QE effects per tranche
Literature estimates, very heterogeneous
F17.3
To be sourced
—
Stablecoin depeg threshold
Definition of the gap to document
F6.6
AQE convention to be decided
—
Part H — Formulary of key calculations
Reference formulas by family with their validity conditions. Full definitions (conventions, units, limit cases) will appear in the fiches.
Family
Formula
Expression
Conditions and pitfalls
F1
Effective rate
(1 + i/m)^m − 1
Explicit periodicity and compounding
F1
Continuous compounding
FV = PV·e^(rT)
Continuous rate ≠ effective rate
F1
NPV
Σ CF_t / (1 + r)^t
t = 0 or t = 1 to be fixed
F1
Gordon
PV = CF₁ / (r − g)
g < r mandatory
F1
Constant annuity
PMT = r·PV / (1 − (1 + r)^−n)
Limit r → 0: PMT = PV / n
F1
Exact Fisher
1 + r_real = (1 + r_nominal)/(1 + π)
No simple subtraction
F1
Currency return
(1 + r_loc)(1 + r_fx) − 1
Cross term
F1
Forward
F = S·e^((r − q)T)
q: dividend or carry yield
F1
Put-call parity
C − P = S·e^(−qT) − K·e^(−rT)
European options
F1
Volatility drag
g ≈ μ − σ²/2
Approximation
F2
DuPont
ROE = net margin × asset turnover × leverage
5-factor version for taxes and interest
F2
Sustainable growth
g = ROE × (1 − payout)
Constant financial structure
F2
Cash conversion cycle
CCC = DIO + DSO − DPO
Period averages
F2
Degree of operating leverage
DOL = contribution margin / EBIT
Costs assumed linear
F3
WACC
E/(D+E)·Ke + D/(D+E)·Kd·(1 − t)
Market values, target structure
F3
Cost of equity (CAPM)
Ke = r_f + β·ERP
Same currency and duration
F3
Levered beta (Hamada)
β_L = β_U·(1 + (1 − t)·D/E)
Risk-free debt assumed
F3
Gordon terminal value
TV = FCF_{n+1} / (WACC − g)
g < WACC; g ≤ potential nominal growth
F3
Value driver
TV = NOPAT_{n+1}·(1 − g/RONIC) / (WACC − g)
RONIC → WACC (fade)
F3
Graham Number
√(22.5 × EPS × BVPS)
Tangible assets
F4
TERP
(P·N + S·n)/(N + n)
Rights issue
F4
Amihud
mean of ∣r∣ / dollar volume
Illiquidity
F4
Abnormal return
AR = R − (α + β·R_m)
Prior estimation window
F5
Bond price
Σ C/(1 + y)^t + N/(1 + y)^T
Accrued-coupon conventions
F5
Modified duration
D* = D_Mac / (1 + y/m)
Not for embedded options
F5
Price change
ΔP/P ≈ −D*·Δy + ½·C·Δy²
Small shocks
F5
Expected loss
EL = PD × LGD × EAD
Comparable PD / LGD measure
F5
Credit spread
s ≈ λ·(1 − R)
Risk-neutral intensity
F5
Distance to default (Merton)
PD = N(−DD)
Risk-neutral or real PD depending on calibration
F6
Impermanent loss
IL = 2√r/(1 + r) − 1
r: price ratio
F6
Constant product
x·y = k
Uniswap v2-type AMM
F6
Health factor
Σ(collateral × liquidation threshold) / debt
Liquidation if < 1
F6
MVRV
market cap / realized cap
Regime indicator
F6
Real staking yield
nominal − issuance dilution
Inflation assumption
F7
Cost of carry
F = S·e^((r + u − y)T)
Non-storable: invalid
F7
Hedge ratio
h* = ρ·σ_S/σ_F
Returns, not levels
F7
3-2-1 crack spread
2 × gasoline + 1 × distillate − 3 × crude
Consistent units
F7
Spark spread
P_elec − heat rate × P_gas
Plant-specific heat rate
F8
CIP
F = S·(1 + i_d)/(1 + i_f)
Basis
F8
Marshall-Lerner
∣ε_X∣ + ∣ε_M∣ > 1
Owner F13.2
F9
Portfolio variance
σ_p² = w′Σw
Σ PSD
F9
Risk contribution
RC_i = w_i·(Σw)_i / σ_p
Sum = σ_p
F9
Sharpe ratio
(R_p − R_f)/σ_p
Autocorrelation correction
F9
Merton (optimal weight)
w* = (μ − r)/(γ·σ²)
CRRA, GBM
F9
Rebalancing bonus
≈ ½·(Σ w_i·σ_i² − σ_p²)
Approximation
F10
Wilson interval
(p + z²/2n ± z·√(p(1−p)/n + z²/4n²))/(1 + z²/n)
Proportions
F10
Robust z-score
0.6745·(x − median)/MAD
Consistent with standard deviation under normality
F10
VIF
1/(1 − R_j²)
Multicollinearity
F10
Bonferroni
α/m
Conservative
F11
GARCH half-life
ln(0.5)/ln(α + β)
α + β < 1
F11
Expected regime duration
1/(1 − p_ii)
Markov-switching
F11
OU half-life
ln 2 / θ
Stationary series
F12
Number of paths
n = (z·σ/ε)²
Target precision
F12
Skill score
1 − Loss_model / Loss_baseline
Baseline mandatory
F13
Lerner index
L = (P − C)/P = 1/∣ε∣
Monopoly
F13
Symmetric Cournot
q* = (a − c)/(b·(n + 1))
P = a − bQ
F13
Tax incidence
consumer share = ε_s/(ε_s − ε_d)
ε_d < 0
F13
CLV
m·r/(1 + d − r)
Constant retention
F13
Social discount rate
ρ = δ + η·g
Ramsey rule
F13
Arrow-Pratt premium
≈ ½·A·σ²
Small risks
F14
Laspeyres
Σp₁q₀ / Σp₀q₀
Substitution bias
F14
Paasche
Σp₁q₁ / Σp₀q₁
—
F14
Fisher
√(P_L·P_P)
Superlative
F14
3-month annualization
(I_t/I_{t−3})⁴ − 1
Noisy
F14
Price-volume-mix decomposition
ΔV = Σq₀Δp + Σp₀Δq + ΣΔpΔq
Cross term explicitly allocated
F15
Solow (growth)
g_Y = α·g_K + (1 − α)·g_L + g_A
Residual = TFP
F15
Steady-state capital
k* = (s/(n + g + δ))^(1/(1 − α))
Solow-Swan
F15
Equilibrium unemployment
u* = s/(s + f)
—
F15
Keynesian multiplier
1/(1 − c(1 − t) + m)
Static
F15
Leontief
x = (I − A)⁻¹·d
Fixed coefficients
F16
Money multiplier
m = (1 + c)/(c + r)
Scarce-reserve regime only
F16
LCR
HQLA / 30-day net outflows
≥ 100%
F16
Bank Z-score
(ROA + E/A)/σ(ROA)
—
F17
Taylor rule
i = r* + π + 0.5(π − π*) + 0.5·output gap
Uncertainty bands
F17
Debt dynamics
d(t+1) = ((1 + r)/(1 + g))·d(t) − pb(t+1) + stock-flow adjustment
r = average effective rate
F17
Stabilizing primary balance
pb* = ((r − g)/(1 + g))·d
—
F17
Probability of a move
(implied rate − current rate)/(rate after − current rate)
Risk premia
F18
NIIP-stabilizing CA
≈ NIIP·g/(1 + g)
Nominal g
F18
Effective protection
ERP_j = (t_j − Σ a_ij·t_i)/(1 − Σ a_ij)
Corden
F18
Grubel-Lloyd
1 − ∣X − M∣/(X + M)
Intra-industry trade
F18
Gains from trade (ACR)
λ^(−1/ε) − 1
λ domestic expenditure share
F18
Regional value content
(TV − VNM)/TV
Rules of origin
F18
Pillar 2 top-up tax
(15% − ETR) × excess profit
By jurisdiction
F19
Parametric VaR
μ + z_α·σ (in loss terms)
Gaussian: alert
F19
Unilateral CVA
≈ (1 − R)·Σ EE(t_i)·marginal PD(t_i)
Wrong-way risk
F19
RAROC
(revenues − costs − expected loss)/economic capital
—
F20
EOQ
√(2DS/H)
Stable demand
F20
M/M/1 queue
ρ = λ/μ; L = ρ/(1 − ρ); W = 1/(μ − λ)
ρ < 1
F20
PERT
(a + 4m + b)/6; variance ((b − a)/6)²
Calibrated estimates
F20
Newsvendor
Q* = F⁻¹(C_u/(C_u + C_o))
—
F20
Value of the stochastic solution
VSS = EEV − RP
—
F20
Feller condition
2κθ ≥ σ²
Variance positivity (CIR, Heston)
Part I — Consistency audit and open points
Cross-review of the twenty families: duplicates, tools without a single owner, erroneous references. Each line proposes a resolution to validate.
No.
Subject
Finding
Proposal
Priority
1
Validation protocols
Three places: F4.6 (signals), F12.13 (simulators), F19.4 (risk measures)
A single validation protocol in F19, relying on F10.4 and F10.5; F4.6 and F12.13 instantiate it
High
2
Boundary F2.10 / F16.4
Bank ratios cited on both sides
F16.4 owner; F2.10 refers
High
3
Boundary F13.8 / F17.7
Policy evaluation and cost-benefit on both families
F13.8 owner of the method (social NPV, externalities); F17.7 applies it to fiscal measures
High
4
Non-existent reference
The HP filter was announced as called by a non-existent « F15.12 »
Fixed: F15.3 and F15.10
High
5
Beta
Five occurrences: F3.1, F4.1, F6.2, F9.1, F10.6
Owner F10.6 (estimation); Hamada in F3.1 and Dimson in F4.1 are variants calling F10.6
High
6
EWMA
Present in F4.1, F11.4, F19.3
Owner F11.4
Medium
7
HHI
F4.8, F9.1, F13.5, F18.6, F18.7, F19.7
A single N1 tool (sum of squared shares); regulatory thresholds only in F13.5
Medium
8
Gini
F6.3 and F13.8
A single tool; owner F13.8
Low
9
Real rate / Fisher
F1.5 and F1.8
Owner F1.8
Low
10
Black-Litterman
F9.2 (expected returns) and F9.4 (methods)
Method in F9.4; F9.2 refers
Low
11
Recession probit
F12.8 and F15.3
Method in F12.8; F15.3 calls
Medium
12
Kelly
F9.4 and F9.9
Formula in F9.4; F9.9 calls
Low
13
Precondition registry
Tests spread across F10.4, F11.2, F11.8, F11.10
A single registry referencing these tests, with identifier, tested hypothesis and failure code
High
14
Real options
F12.12; F3 does not mention them explicitly
F12.12 owner; F3 adds a reference for companies without predictable flows
Medium
15
Nowcasting
F11.11, F12.8, F15.8
Engine in F12.8; F11.11 provides MIDAS and DFM; F15.8 the indicators
Medium
16
Shapley
F13.6, F14.11, F19.10, F20.8
Owner F13.6; the others call
Low
17
IRRBB
Duration in F5.2; IRRBB in F16.4
F16.4 owner; calls F5.2
Low
18
Dynamics of a stock ratio
Public debt (F17.6) and NIIP (F18.8) share the same form
One generic parameterized N1 tool (stock / GDP); separate applications
Medium
19
Annualization
252 in F4, 365 in F6, others elsewhere
Single decision table in F1.1 by asset class
High
20
Drawdown
Listed in F4.1 and F6.2
Owner F19; remove from F4 and F6 lists
Low
21
Heuristics
Heterogeneous labeling (Stock-to-Flow, COT, Baltic, ECI, copper/gold…)
A « heuristic » flag in the envelope; closed list maintained
Medium
22
Scopes to be validated
See next table
Human decision before the fiche phase
High
I.2 Scopes to validate
Ref
Notion
Open question
F1.9
Savings, retirement, elementary actuarial
Boundary with F9.5 (decumulation) and F15.9 (pensions)
F10.9
Supervised learning
Do not create a 21st family; confirm anchoring in F10
F11.13
Frequency-domain analysis
Real usefulness for AQE?
F13.3
Behavioral economics
Descriptive only; parameters to be sourced
F16.9
CBDC and payments
Scenarios only
F17.10
Supply-side, social, climate policies
Partial coverage by F13
F18.11
International taxation
Boundary with taxation (outside the 20 families)
F19.8
Cyber risk (FAIR)
Outside the quantitative core?
F19.14
Emerging risks (climate, geopolitics)
Heuristics, indices to publish with sensitivity
F6
Foundation models and RL
Exploratory: confirm status
Part J — Implementation plan
J.1 Layers
Layer
Content
Why
Exit criterion
Layer 0 — Infrastructure
Result envelope, typed error codes, versioning, logging (seeds, versions, parameters), decimal arithmetic, fiche registry, golden-test framework
No calculation is deliverable without traceability
Every call returns the full envelope; typed refusals tested
Layer 1 — Most shared N1 tools
F1.1, F1.2, F1.5, F1.6, F1.10; F10.1, F10.4, F10.6, F10.10, F10.11; F11.2 and F11.14; F12.9; F20.1 and F20.11
They have the most dependents
Golden tests, property tests, differential tests on each tool
Layer 2 — Pivot tools and methods
F9 (CAPM, Sharpe), F5.1–5.3, F3.2 (DCF), F2.2–2.5, F14.1, F19.2–19.4
Feed the main N3 engines
Literature reference cases; robustness and confidence_status
Layer 3 — N2 methods by family
In dependency-matrix order
Complete each family with checks and alternatives
Fiches at « verified » status
Layer 4 — N3 engines
Company valuation, portfolio risk, inflation analysis, series diagnostic, robustness audit
Orchestrate several methods and expose the gaps
Robustness audit (F19.11) passed
Recommended pilot
Families 1, 3 and 10 complete
They feed most of the others
Fiche template validated on these three families
J.2 Definition of « done » for a fiche
	•	Complete fiche following the standard template (13 fields).
	•	At least three golden tests from a cited source.
	•	Property tests (monotonicity, scale and unit invariance, limit cases).
	•	Differential test: second independent implementation or closed form.
	•	Typed refusal codes for each precondition.
	•	Limits, alternatives and switching conditions documented.
	•	Constants and thresholds parameterized, versioned, dated and sourced.
	•	Output conforming to the envelope, with robustness and confidence_status.
J.3 Next steps
	•	Catalog validation: mark each method « keep », « postpone » or « remove ».
	•	Audit resolution (Part I): single owners, single validation protocol, precondition registry.
	•	Pilot fiches on families 1, 3 and 10 to test the template.
	•	Layer 0 in Cursor: envelope, error codes, versioning, golden tests.
	•	Recheck of constants « to be sourced » in Part G as fiches are written.
Annexes
Annex 1 — Acronyms
Acronym
Meaning
Acronym
Meaning
PCA
Principal component analysis
GARCH
Generalized Autoregressive Conditional Heteroskedasticity
ADF
Augmented Dickey-Fuller
GEKS
Gini-Eltetö-Köves-Szulc
ALM
Asset-Liability Management
GMM
Generalized Method of Moments
AMM
Automated Market Maker
GPD
Generalized Pareto Distribution
ANR / ANCC
Adjusted net asset value / corrected book net assets (French terms)
HAC
Heteroskedasticity and Autocorrelation Consistent
APV
Adjusted Present Value
HHI
Herfindahl-Hirschman Index
ARDL
Autoregressive Distributed Lag
HP
Hodrick-Prescott
ASRF
Asymptotic Single Risk Factor
HQLA
High-Quality Liquid Assets
BEER / FEER
Behavioral / Fundamental Equilibrium Exchange Rate
IIS
Irreducible Infeasible Subsystem
BFR / FRNG
Working capital requirement / net working capital (French terms)
HICP
Harmonised Index of Consumer Prices
BL
Black-Litterman
IRB
Internal Ratings-Based
BPM6
Balance of Payments Manual, 6th edition
IRRBB
Interest Rate Risk in the Banking Book
BVAR
Bayesian VAR
KKT
Karush-Kuhn-Tucker
CAF
Cash flow from operations (French term)
LCOE
Levelized Cost of Energy
CAGR
Compound Annual Growth Rate
LCR / NSFR
Liquidity Coverage Ratio / Net Stable Funding Ratio
CAPE
Cyclically Adjusted P/E
LDA
Loss Distribution Approach
CAPM
Capital Asset Pricing Model
LGD / PD / EAD
Loss Given Default / Probability of Default / Exposure at Default
CBDC
Central Bank Digital Currency
LSM
Least-Squares Monte Carlo
CDS
Credit Default Swap
LTM / NTM
Last / Next Twelve Months
CET1
Common Equity Tier 1
MCDA
Multi-Criteria Decision Analysis
CIP / UIP
Covered / Uncovered Interest Parity
MCS
Model Confidence Set
CLV
Customer Lifetime Value
MIRR
Modified Internal Rate of Return
CMS
Constant Market Share
MRIO
Multi-Regional Input-Output
CPD
Country-Product-Dummy
NAIRU
Non-Accelerating Inflation Rate of Unemployment
CRRA / CARA
Constant Relative / Absolute Risk Aversion
NIIP
Net International Investment Position
CVA
Credit Valuation Adjustment
OAS
Option-Adjusted Spread
DCF
Discounted Cash Flow
OIS
Overnight Index Swap
DDM
Dividend Discount Model
PBO
Probability of Backtest Overfitting
DEA
Data Envelopment Analysis
PME
Public Market Equivalent
DFM
Dynamic Factor Model
PPP
Purchasing Power Parity
DiD
Difference-in-Differences
PPML
Poisson Pseudo-Maximum Likelihood
DSA
Debt Sustainability Analysis
PSI
Population Stability Index
DSCR
Debt Service Coverage Ratio
PVM
Price-volume-mix
DV01
Dollar Value of 1 basis point
RWA
Risk-Weighted Assets
ECL
Expected Credit Loss
SAA / TAA
Strategic / Tactical Asset Allocation
EE / EPE / PFE
Expected Exposure / Expected Positive Exposure / Potential Future Exposure
SOTP
Sum of the Parts
ERC
Equal Risk Contribution
SVAR
Structural VAR
ES
Expected Shortfall
TWR / MWR
Time-Weighted / Money-Weighted Return
ETS
Error, Trend, Seasonal
UFR
Ultimate Forward Rate
EVT
Extreme Value Theory
VaR
Value at Risk
FDV
Fully Diluted Valuation
NPV / IRR
Net Present Value / Internal Rate of Return
FFO
Funds From Operations
VECM
Vector Error Correction Model
FRTB
Fundamental Review of the Trading Book
WACC
Weighted Average Cost of Capital
FTP
Funds Transfer Pricing
YTM
Yield To Maturity
Annex 2 — Framing references by family
Family
References
F1
Hull; Fabozzi; CFA curriculum (financial mathematics, derivatives)
F2
IFRS standards; financial analysis textbooks; Altman, Ohlson, Piotroski, Beneish, Sloan
F3
Damodaran; Koller / McKinsey; Greenwald; Mauboussin
F4
Fama-French; Carhart; Harvey-Liu-Zhu; López de Prado; Almgren-Chriss
F5
Fabozzi; Hull; Basel (IRB); IFRS 9; Duffie-Singleton; Merton
F6
Burniske; protocol documents; MiCA; on-chain literature (to be sourced)
F7
Schwartz; Gibson-Schwartz; Gorton-Rouwenhorst; Working; Boons-Prado
F8
Garman-Kohlhagen; Rogoff; Lustig-Roussanov-Verdelhan; Evans-Lyons; IMF (ARA)
F9
Markowitz; Black-Litterman; DeMiguel; López de Prado; Brinson; Lo (2002)
F10
Politis-Romano; Benjamini-Hochberg; White; Hansen; Clauset et al.; Hyndman-Fan
F11
Hamilton; Johansen; Bai-Perron; Engle; Pesaran; Callaway-Sant’Anna
F12
Hyndman; Makridakis (M4, M5); Andersen; Longstaff-Schwartz; Gneiting
F13
Varian; Mas-Colell; BLP; Mincer; Kaplan-Meier; Cox
F14
Diewert; ILO / Eurostat / OECD (index manuals); Konüs; Fisher
F15
Romer; Galí; Walsh; Solow; Leontief; Holston-Laubach-Williams
F16
Basel / BIS / ECB; Diamond-Dybvig; Adrian-Brunnermeier; Eisenberg-Noe
F17
Taylor; Woodford; Gürkaynak-Sack-Swanson; Bohn; IMF (DSA)
F18
Feenstra; Head-Mayer; Antràs; Anderson-van Wincoop; Santos Silva-Tenreyro; Arkolakis-Costinot-Rodríguez-Clare
F19
McNeil-Frey-Embrechts; Jorion; Artzner; Kupiec; Christoffersen; Acerbi-Székely; SR 11-7
F20
Boyd-Vandenberghe; Bertsimas; Winston; Rockafellar-Uryasev; Smith-Winkler
