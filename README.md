# Models, Tokens and Cost – LLM Evaluation

## 1. Project Overview

This project evaluates major Large Language Model (LLM) families, analyzes token consumption for different text types, estimates API usage costs, and checks whether text samples fit within different context-window limits.

The project is developed using Python and includes automated testing to validate token counting, cost estimation, and context checking.

### Project Objectives

- Compare GPT, Claude, Llama, and Gemini model families.
- Identify model owners, weight availability, context windows, and strengths.
- Count tokens for five different text samples using `tiktoken`.
- Calculate words-per-token ratios.
- Estimate daily and monthly API costs.
- Check text compatibility with 8K and 128K context windows.
- Recommend models for public customer-support and private on-premise applications.
- Validate the implementation using automated tests and coverage analysis.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and comparison tables |
| tiktoken | Token counting |
| Pytest | Automated testing |
| pytest-cov | Test coverage |
| JSON | Cost result storage |
| CSV | Token and context result storage |
| Git | Version control |
| GitHub | Source code hosting |

## 3. Project Structure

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
│   ├── cost_results.json
│   └── context_results.csv
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## 4. LLM Family Comparison

The project compares four major LLM families.

| Family | Owner | Weights | Strengths |
|---|---|---|---|
| GPT | OpenAI | Closed | API integration, tool calling, cost efficiency |
| Claude | Anthropic | Closed | Long-context analysis, coding, reasoning |
| Llama | Meta | Open-weight | Local deployment, multimodal AI, customization |
| Gemini | Google | Closed | Multimodal processing, coding, agentic workflows |

### Representative models configured in the project

| Family | Representative Model | Context Window recorded in code |
|---|---|---:|
| GPT | GPT-6 Luna | 1,050,000 tokens |
| Claude | Claude Opus 5.5 | 1,000,000 tokens |
| Llama | Llama 4 Scout | 10M advertised; 256K trained |
| Gemini | Gemini 3.8 Flash | 1,048,576 tokens |

**Note:** These model names and context-window figures are the values currently configured in the project. They should be verified against current official provider documentation before being treated as production specifications. The GPT-6 Luna entry and its associated documentation URL and pricing are not independently verified public model specifications.

### Official documentation

- [OpenAI Models](https://developers.openai.com/api/docs/models/)
- [Anthropic Models](https://platform.claude.com/docs/en/models/overview)
- [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)
- [Google Gemini Models](https://ai.google.dev/gemini-api/docs/models)

## 5. Token Counting

The `token_counter.py` module uses the `tiktoken` library with the `cl100k_base` encoding.

Five text samples are analyzed:

1. Sentence
2. Paragraph
3. Synthetic Page
4. JSON
5. Tamil

For every sample, the program calculates:

- Word count
- Token count
- Words-per-token ratio

### Formula

```text
Words Per Token = Number of Words / Number of Tokens
```

The word count uses whitespace-separated units. This is an approximation, especially for multilingual text and JSON.

### Actual Execution Results

| Text Type | Words | Tokens | Words Per Token |
|---|---:|---:|---:|
| Sentence | 12 | 14 | 0.857 |
| Paragraph | 37 | 43 | 0.860 |
| Synthetic Page | 740 | 841 | 0.880 |
| JSON | 14 | 41 | 0.341 |
| Tamil | 6 | 72 | 0.083 |

### Observations

- The sentence and paragraph have similar words-per-token ratios.
- The synthetic page contains more tokens because it is created by repeating a sample passage 20 times.
- JSON produces more tokens relative to its whitespace-separated word count because of structural characters and formatting.
- The Tamil sample produces a higher token count relative to its whitespace-separated word count.
- Tokenization varies by language and model tokenizer.

**Tokenizer limitation:** `cl100k_base` is a GPT-oriented tokenizer. These results should not be treated as exact token counts for Claude, Llama, or Gemini.

The output is saved to:

```text
results/token_results.csv
```

## 6. API Cost Estimation

The `cost_estimator.py` module estimates API usage costs based on input and output token consumption.

### Cost Formula

```text
Input Cost =
(Input Tokens / 1,000,000) × Input Price

Output Cost =
(Output Tokens / 1,000,000) × Output Price

Total Cost = Input Cost + Output Cost
```

### Project Assumptions

| Parameter | Value |
|---|---:|
| Chats per day | 1,000 |
| Input tokens per chat | 1,500 |
| Output tokens per chat | 400 |
| Input price per 1M tokens | $0.10 |
| Output price per 1M tokens | $0.50 |
| Days per month | 30 |

The prices are illustrative values configured in the project, not verified current provider pricing.

### Daily Cost Calculation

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

Daily Total Cost
= $0.15 + $0.20
= $0.35
```

### Monthly Cost Calculation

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

Monthly Total Cost
= $4.50 + $6.00
= $10.50
```

### Actual Cost Results

| Metric | Result |
|---|---:|
| Daily input tokens | 1,500,000 |
| Daily output tokens | 400,000 |
| Monthly input tokens | 45,000,000 |
| Monthly output tokens | 12,000,000 |
| Daily estimated cost | $0.35 |
| Monthly estimated cost | $10.50 |

The results are saved to:

```text
results/cost_results.json
```

## 7. Context Window Checking

The `context_checker.py` module checks whether each sample text fits within two context-window limits.

| Context Window | Token Limit |
|---|---:|
| 8K | 8,192 |
| 128K | 131,072 |

The program returns:

- `FITS` – Text is within the context limit.
- `EXCEEDS` – Text exceeds the context limit.

### Actual Execution Results

| Text Type | Tokens | 8K Context | 128K Context |
|---|---:|---|---|
| Sentence | 14 | FITS | FITS |
| Paragraph | 43 | FITS | FITS |
| Synthetic Page | 841 | FITS | FITS |
| JSON | 41 | FITS | FITS |
| Tamil | 72 | FITS | FITS |

**Observation:** All five sample texts fit within both the 8K and 128K context-window limits.

The results are saved to:

```text
results/context_results.csv
```

## 8. Model Recommendations

### A. Public Customer-Support Bot

**Recommended approach: Hosted GPT API**

1. A hosted API avoids managing model-serving infrastructure.
2. It can support high-volume customer interactions.
3. Function calling can integrate with business applications.
4. Token-based pricing makes usage estimation possible.
5. It can integrate with company knowledge bases and customer-support systems.

The final model should be selected after checking current pricing, availability, performance, and business requirements.

### B. Private On-Premise Tool

**Recommended approach: Meta Llama 4 Scout**

1. Downloadable weights enable organization-controlled deployment.
2. It allows customization under the applicable model license.
3. It supports multimodal text and image understanding.
4. It reduces dependence on external model API providers.
5. It requires suitable GPU infrastructure and security controls.

On-premise deployment should be evaluated based on available hardware, licensing, privacy, and operating costs.

## 9. Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- Visual Studio Code or another Python IDE
- Internet connection for installing dependencies

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost.git
```

### Step 2: Navigate to the project

```bash
cd Week4_Assessment-Task-1-Models-Tokens-and-Cost
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python main.py
```

The main program executes all project modules and saves the results in the `results/` directory.

## 10. Automated Testing

The project includes automated tests using `pytest`.

### Run all tests

```bash
python -m pytest -v
```

### Run tests with coverage

```bash
python -m pytest --cov=src --cov-report=term-missing
```

### Actual Test Execution Results

```text
collected 14 items

tests/test_context_checker.py
2 passed

tests/test_cost_estimator.py
6 passed

tests/test_token_counter.py
6 passed

14 passed in 2.40s
```

### Test Coverage Results

| Module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| context_checker.py | 17 | 1 | 94% |
| cost_estimator.py | 50 | 2 | 96% |
| model_comparison.py | 11 | 11 | 0% |
| recommendations.py | 12 | 12 | 0% |
| token_counter.py | 26 | 2 | 92% |
| **Total** | **116** | **28** | **76%** |

The model comparison and recommendation modules currently have no automated test coverage. Additional tests can improve overall coverage.

## 11. Error Handling and Validation

The project includes validation for:

- Negative token counts.
- Invalid token-count data types.
- Negative prices.
- Non-finite prices.
- Invalid calculation-day values.
- Zero calculation days.
- Invalid text input types.

These validations help prevent incorrect input values from producing misleading results.

## 12. Limitations

1. Token counts use `cl100k_base`, which may differ from other model tokenizers.
2. Words-per-token is an approximation, especially for multilingual text and JSON.
3. The synthetic page is generated by repeating a sample passage 20 times.
4. API costs depend on configured input and output prices.
5. Actual provider pricing may change.
6. Context-window specifications are model-specific and may change.
7. Model comparisons do not represent actual benchmark testing.
8. The project does not make live API calls or measure real-world model performance.
9. On-premise models require suitable hardware and infrastructure.

## 13. Fairness and Responsible AI

LLM deployment should consider fairness, privacy, security, and reliability.

- Model outputs can contain incorrect or biased information.
- Language performance may vary between different languages.
- Sensitive personal and business information should be protected.
- Human review should be used for high-impact decisions.
- Models should be evaluated using representative datasets.
- Licensing and deployment requirements should be checked before implementation.

The model recommendations in this project are technical starting points and are not guarantees of suitability.

## 14. Future Improvements

- Add automated tests for model comparison and recommendations.
- Support model-specific tokenizers.
- Verify and update model names and context-window specifications.
- Use configurable and verified API pricing.
- Compare actual model response quality and latency.
- Add visual charts for token consumption and cost.
- Add more multilingual text samples.
- Introduce automated GitHub Actions testing.

## 15. Author and GitHub Repository

**GitHub Profile:** [kalyanasundar66](https://github.com/kalyanasundar66)

**Project Repository:** [Week 4 Assessment – Task 1: Models, Tokens and Cost](https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost)

**Primary Technologies:** Python, Pandas, tiktoken, Pytest

---

## Project Completion Summary

| Requirement | Status |
|---|---|
| LLM family comparison | Completed |
| Token counting for five text samples | Completed |
| API cost estimation | Completed |
| 8K and 128K context checking | Completed |
| Public and private model recommendations | Completed |
| Automated unit tests | 14 passed |
| Test coverage measurement | 76% |
| CSV and JSON result generation | Completed |
| GitHub push | Completed |

**Final Status:** Project execution completed successfully. All 14 automated tests passed, and the generated token, cost, and context results were saved in the `results/` directory.