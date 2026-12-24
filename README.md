# Models, Tokens and Cost – LLM Evaluation

## Project Overview

This project compares major Large Language Model (LLM) families, measures token usage across different types of text, estimates API usage costs, and checks whether sample texts fit within different context-window limits.

The project uses Python, Pandas, and OpenAI's `tiktoken` library to perform token analysis and cost calculations. It also includes automated unit tests using `pytest`.

The objective is to understand how different LLM families compare and how token consumption affects application cost and deployment decisions.

## Objectives

- Compare GPT, Claude, Llama, and Gemini model families.
- Identify model owners, weight availability, context windows, and strengths.
- Count tokens for five different text samples using `tiktoken`.
- Calculate words-per-token ratios.
- Estimate daily and monthly API costs.
- Check whether text fits within 8K and 128K context windows.
- Recommend models for public customer support and private on-premise applications.
- Validate the implementation using automated tests and code coverage.

## Project Structure

```text
Models-Tokens-and-Cost/
│
├── src/
│   ├── __init__.py
│   ├── model_comparison.py
│   ├── token_counter.py
│   ├── cost_estimator.py
│   ├── context_checker.py
│   └── recommendations.py
│
├── tests/
│   ├── __init__.py
│   ├── test_context_checker.py
│   ├── test_cost_estimator.py
│   └── test_token_counter.py
│
├── results/
│   ├── token_results.csv
│   └── cost_results.json
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

`context_results.csv` is also generated in the results directory when the main program runs.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and comparison tables |
| tiktoken | Token counting |
| Pytest | Automated testing |
| Pytest-cov | Test coverage measurement |
| JSON | Cost result storage |
| CSV | Token and context result storage |
| Git and GitHub | Version control and project submission |

## 1. LLM Family Comparison

The project compares four major LLM families.

| Model Family | Owner | Weights | Strengths |
|---|---|---|---|
| GPT | OpenAI | Closed | API integration, tool calling, cost-sensitive applications |
| Claude | Anthropic | Closed | Long-context analysis, coding, reasoning |
| Llama | Meta | Open-weight | Local deployment, customization, multimodal capabilities |
| Gemini | Google | Closed | Multimodal processing, coding, agentic workflows |

### Representative models configured in the project

| Family | Representative model | Context window recorded in code |
|---|---|---:|
| GPT | GPT-6 Luna | 1,050,000 tokens |
| Claude | Claude Opus 5.5 | 1,000,000 tokens |
| Llama | Llama 4 Scout | 10M advertised; 256K trained |
| Gemini | Gemini 3.8 Flash | 1,048,576 tokens |

**Important:** These are the values currently recorded in the project source code, not independently verified guarantees. Model names, model IDs, context limits, and availability can change. Verify each entry against current provider documentation before using it for a production decision.

### Official documentation links

- OpenAI: https://developers.openai.com/api/docs/models/
- Anthropic: https://platform.claude.com/docs/en/models/overview
- Meta Llama: https://ai.meta.com/blog/llama-4-multimodal-intelligence/
- Google Gemini: https://ai.google.dev/gemini-api/docs/models

## 2. Token Counting

The `token_counter.py` module uses the `cl100k_base` tokenizer from the `tiktoken` library.

Five sample text types are analyzed:

1. Sentence
2. Paragraph
3. Synthetic Page
4. JSON
5. Tamil text

For each sample, the program calculates:

- Word count
- Token count
- Words-per-token ratio

### Formula

```text
Words per Token = Number of Words / Number of Tokens
```

The project uses whitespace-separated word counting. This is an approximation, especially for multilingual text and structured JSON.

**Tokenizer limitation:** `cl100k_base` is a GPT-oriented tokenizer. Other model families may tokenize the same text differently. Therefore, these counts should not be treated as exact token usage for Claude, Llama, or Gemini.

### Results

The actual results are generated dynamically and saved to:

```text
results/token_results.csv
```

The CSV contains:

| Column | Description |
|---|---|
| Text Type | Sample category |
| Words | Whitespace-separated word count |
| Tokens | Token count |
| Words Per Token | Calculated ratio |

## 3. API Cost Estimation

The `cost_estimator.py` module calculates estimated LLM API costs using input and output token consumption.

### Cost formula

```text
Input Cost = (Input Tokens / 1,000,000) × Input Price

Output Cost = (Output Tokens / 1,000,000) × Output Price

Total Cost = Input Cost + Output Cost
```

### Assumptions used in this project

| Parameter | Value |
|---|---:|
| Chats per day | 1,000 |
| Input tokens per chat | 1,500 |
| Output tokens per chat | 400 |
| Input price per 1M tokens | $0.10 |
| Output price per 1M tokens | $0.50 |
| Days per month | 30 |

The prices above are illustrative project inputs, not verified current provider pricing.

### Daily calculation

```text
Daily Input Tokens
= 1,000 × 1,500
= 1,500,000

Daily Output Tokens
= 1,000 × 400
= 400,000

Input Cost
= (1,500,000 / 1,000,000) × $0.10
= $0.15

Output Cost
= (400,000 / 1,000,000) × $0.50
= $0.20

Total Daily Cost
= $0.15 + $0.20
= $0.35
```

### Monthly calculation

```text
Monthly Input Tokens
= 1,500,000 × 30
= 45,000,000

Monthly Output Tokens
= 400,000 × 30
= 12,000,000

Monthly Input Cost
= (45,000,000 / 1,000,000) × $0.10
= $4.50

Monthly Output Cost
= (12,000,000 / 1,000,000) × $0.50
= $6.00

Total Monthly Cost
= $4.50 + $6.00
= $10.50
```

### Estimated cost summary

| Metric | Result |
|---|---:|
| Daily input tokens | 1,500,000 |
| Daily output tokens | 400,000 |
| Monthly input tokens | 45,000,000 |
| Monthly output tokens | 12,000,000 |
| Daily estimated cost | $0.35 |
| Monthly estimated cost | $10.50 |

The results are saved in:

```text
results/cost_results.json
```

The estimator also validates token counts, token types, prices, and the number of calculation days.

## 4. Context Window Checking

The `context_checker.py` module checks whether each sample text fits within two context-window limits.

| Context window | Token limit |
|---|---:|
| 8K | 8,192 |
| 128K | 131,072 |

The program calculates the token count for each sample and returns one of two statuses:

- `FITS` – The text is within the context limit.
- `EXCEEDS` – The text is larger than the context limit.

The current five sample texts fit within both configured context windows.

The results are saved to:

```text
results/context_results.csv
```

## 5. Model Recommendations

### A. Public Customer-Support Bot

**Recommended approach: Hosted GPT API**

1. A hosted API avoids the need to manage model-serving infrastructure.
2. It can support high-volume customer interactions.
3. Function calling can integrate with business applications.
4. Token-based pricing makes usage estimation possible.
5. It can connect with company knowledge bases and customer-support systems.

The exact model and pricing should be selected after checking current provider documentation and testing response quality.

### B. Private On-Premise Tool

**Recommended approach: Meta Llama 4 Scout**

1. Downloadable weights enable organization-controlled deployment.
2. It allows customization under the applicable model license.
3. It supports multimodal text and image understanding.
4. It reduces dependence on external model API providers.
5. It requires suitable GPU infrastructure and security controls.

On-premise deployment should be evaluated against available hardware, model requirements, licensing, privacy, and operational costs.

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- Visual Studio Code or another Python IDE
- Internet connection for installing dependencies

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost.git
```

### Step 2: Open the project directory

```bash
cd Week4_Assessment-Task-1-Models-Tokens-and-Cost
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 6: Run the project

```bash
python main.py
```

The program performs model comparison, token analysis, cost estimation, context checking, and model recommendations.

Generated CSV and JSON files are stored in the `results/` directory.

## 7. Running Automated Tests

The project includes automated tests for token counting, cost estimation, and context-window checking.

### Run all tests

```bash
python -m pytest -v
```

### Run tests with coverage

```bash
python -m pytest --cov=src --cov-report=term-missing
```

### Test results

**Latest recorded test execution:**

```text
collected 14 items

14 passed in 2.40s
```

### Test coverage

| Module | Coverage |
|---|---:|
| context_checker.py | 94% |
| cost_estimator.py | 96% |
| model_comparison.py | 0% |
| recommendations.py | 0% |
| token_counter.py | 92% |
| **Total** | **76%** |

The model comparison and recommendation modules are not currently covered by automated tests. Adding tests for these modules would improve overall coverage.

## 8. Error Handling and Validation

The cost estimator includes validation for:

- Negative token counts
- Invalid token-count data types
- Negative prices
- Non-finite prices
- Invalid calculation-day values
- Zero calculation days

The token counter checks that input text is a string.

These checks help prevent invalid inputs from producing misleading results.

## 9. Limitations

1. Token counts use `cl100k_base`, which may differ from other model tokenizers.
2. Words-per-token is an approximate metric, not a universal language measurement.
3. The synthetic page is created by repeating a sample passage 20 times; it is not a real document page.
4. API cost estimates depend on the configured input and output prices.
5. Actual provider costs may vary based on model, region, cached tokens, batch processing, and other billing rules.
6. Context-window values are model-specific and may change.
7. Model comparison results do not represent a benchmark of actual response quality.
8. The current project does not make live API calls or measure real-world model performance.
9. On-premise deployment requires suitable hardware and infrastructure.

## 10. Fairness and Responsible AI Note

LLM selection should consider more than cost and context-window size.

- Model outputs can contain incorrect or biased information.
- Different languages may receive different levels of model performance.
- Sensitive personal or business information should be protected.
- Human review should be used for high-impact decisions.
- Models should be evaluated using representative datasets.
- Deployment decisions should consider privacy, security, accessibility, and licensing.

The recommendations in this project are intended as technical starting points, not guarantees of model suitability.

## 11. Future Improvements

- Add automated tests for model comparison and recommendations.
- Add support for model-specific tokenizers.
- Verify and update model names, context windows, and official documentation links.
- Add configurable API prices instead of fixed assumptions.
- Compare actual model response quality and latency.
- Add charts for token consumption and cost analysis.
- Add support for additional languages and larger document samples.
- Add automated GitHub Actions testing.

## 12. Author and Repository

**GitHub:** [kalyanasundar66](https://github.com/kalyanasundar66)

**Repository:** [Week 4 Assessment – Task 1: Models, Tokens and Cost](https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost)

**Primary technologies:** Python, Pandas, tiktoken, Pytest

---

**Project Status:** Implementation completed, 14 automated tests passed, and changes pushed to the `main` branch.