# Models, Tokens and Cost Analysis

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Tests](https://img.shields.io/badge/Tests-46%20Passed-success)
![Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen)
![Branch Coverage](https://img.shields.io/badge/Branch%20Coverage-100%25-brightgreen)
![Status](https://img.shields.io/badge/Project-Completed-success)

## 1. Project Overview

The **Models, Tokens and Cost Analysis** project explores the practical considerations involved in selecting and using Large Language Models (LLMs).

It compares representative LLM families, measures token usage across different types of text, estimates API usage costs, evaluates text against configurable context-window sizes, and provides deployment recommendations for different business scenarios.

The project is developed using Python and includes automated unit tests with pytest and coverage analysis.

### Objectives

- Compare representative models from major LLM families.
- Understand the relationship between words and tokens.
- Count tokens in sentences, paragraphs, synthetic documents, JSON and Tamil text.
- Estimate input and output token costs.
- Calculate daily and monthly usage expenses.
- Check whether text fits within different context-window sizes.
- Recommend suitable deployment approaches for public and private applications.
- Validate functionality using automated tests and code coverage.

---

## 2. Project Features

### 2.1 LLM Family Comparison

The project compares four major LLM families and their representative models.

| LLM Family | Owner | Representative Model | Model ID / Deployment | Weights | Context Window | Strengths | Official Source | Verified Date |
|---|---|---|---|---|---|---|---|---|
| GPT | OpenAI | GPT-6 Luna | `gpt-6-luna` | Closed | 1,050,000 tokens | Cost-sensitive workloads, API integration, tool calling | [OpenAI Models](https://developers.openai.com/api/docs/models/gpt-6-luna) | 2026-12-24 |
| Claude | Anthropic | Claude Opus 5.6 | `claude-opus-5-6` | Closed | 1,000,000 tokens | Long-running agentic coding and knowledge work | [Anthropic Models](https://platform.claude.com/docs/en/models/opus-5-6/overview) | 2026-12-24 |
| Llama | Meta | Llama 4 Scout | Deployment ID depends on runtime | Open-weight | 10M tokens | Multimodal text and image understanding, long-context processing, local deployment | [Meta Llama 4](https://dev.meta.ai/llama/docs/model-cards-and-prompt-formats/llama4) | 2026-12-24 |
| Gemini | Google | Gemini 3.8 Flash | `gemini-3.8-flash` | Closed | 1,048,576 tokens | Agentic workflows, coding, interactive video understanding | [Google Gemini](https://docs.cloud.google.com/gemini/platform/models/gemini-3-8-flash) | 2026-12-24 |

**Comparison considerations:**

- GPT: Closed-weight model family from OpenAI.
- Claude: Closed-weight model family from Anthropic.
- Llama: Meta's open-weight model family, supporting self-managed deployment subject to licensing and infrastructure requirements.
- Gemini: Closed-weight model family from Google.

**Note:** Model identifiers, availability, context windows and capabilities can change. The values shown are the specifications recorded in the project's comparison module. Verify the linked provider documentation before making production deployment decisions.

### 2.2 Token Counting

The project uses the `tiktoken` Python library to calculate token counts.

**Tokenizer configuration:**

- Encoding: `cl100k_base`
- Tokenization method: `encode_ordinary()`
- Word counting method: Python `split()`

Five types of sample text are evaluated:

1. Sentence
2. Paragraph
3. Synthetic Page
4. JSON
5. Tamil

**Token-counting results:**

| Text Type | Words | Tokens | Words per Token |
|---|---:|---:|---:|
| Sentence | 12 | 14 | 0.857 |
| Paragraph | 37 | 43 | 0.860 |
| Synthetic Page | 740 | 841 | 0.880 |
| JSON | 14 | 41 | 0.341 |
| Tamil | 6 | 72 | 0.083 |

The results demonstrate that token counts depend on the text and tokenizer. Words and tokens are not equivalent.

JSON syntax and multilingual text can produce substantially different token-to-word ratios.

**Synthetic Page note:** The page sample is a synthetic, page-like text created by repeating the same paragraph 20 times. It is used to approximate a longer document for token-counting practice; it is not a real scanned or formatted page.

**Important:** The `cl100k_base` encoding is used as a consistent comparison tokenizer. It does not necessarily represent the tokenizer used by every model provider.

### 2.3 LLM Cost Estimation

The cost estimator calculates estimated expenses using configurable input and output prices.

**Implementation function:**

The `estimate_cost()` function is implemented in `src/cost_estimator.py`.

```python
def estimate_cost(
    input_tokens,
    output_tokens,
    price_in=PRICE_IN,
    price_out=PRICE_OUT,
):
    """Return total estimated API cost in USD."""
```

The input and output prices are expressed in USD per one million tokens.

**Illustrative pricing assumptions:**

| Token Type | Price per 1 Million Tokens |
|---|---:|
| Input tokens | $0.10 |
| Output tokens | $0.50 |

**Default usage assumptions:**

- Chats per day: 1,000
- Input tokens per chat: 1,500
- Output tokens per chat: 400
- Days per month: 30

#### Per-chat cost

| Component | Estimated Cost |
|---|---:|
| Input | $0.00015 |
| Output | $0.00020 |
| **Total** | **$0.00035** |

#### Daily cost

| Component | Estimated Cost |
|---|---:|
| Input | $0.15 |
| Output | $0.20 |
| **Total** | **$0.35** |

#### Monthly cost

| Component | Monthly Token Usage | Estimated Cost |
|---|---:|---:|
| Input | 45,000,000 | $4.50 |
| Output | 12,000,000 | $6.00 |
| **Total** | **57,000,000** | **$10.50** |

#### Calculation formula

Input cost:

`(Input Tokens / 1,000,000) x Input Price`

Output cost:

`(Output Tokens / 1,000,000) x Output Price`

Total cost:

`Input Cost + Output Cost`

**Pricing clarification:** The input price of $0.10 and output price of $0.50 per 1 million tokens are configurable illustrative assumptions used for this assessment. They are not verified current prices for GPT, Claude, Llama or Gemini. The estimator demonstrates the calculation methodology. Actual billing depends on the selected provider, model, token categories, caching, tools and other applicable charges.

### 2.4 Context Window Checker

The context checker evaluates whether sample text fits within configurable context-window sizes.

The project uses four comparison scenarios:

| Context Scenario | Token Limit |
|---|---:|
| 8K | 8,192 |
| 32K | 32,768 |
| 128K | 131,072 |
| 1M | 1,048,576 |

For each sample, the checker calculates:

- FITS or EXCEEDS status.
- Percentage of context used.
- Remaining token capacity.

The evaluation uses the following formulas:

`Context Usage (%) = (Tokens Used / Context Limit) x 100`

`Remaining Tokens = max(Context Limit - Tokens Used, 0)`

All five sample texts fit within the four configured comparison scenarios.

The context checker also validates input types and values, rejecting invalid token counts and context limits.

#### Required 8K and 128K Context Comparison

The following table shows whether each sample text fits within the two context-window sizes required by the assessment.

| Text Type | Tokens | 8K Context (8,192) | 128K Context (131,072) |
|---|---:|---|---|
| Sentence | 14 | FITS | FITS |
| Paragraph | 43 | FITS | FITS |
| Synthetic Page | 841 | FITS | FITS |
| JSON | 41 | FITS | FITS |
| Tamil | 72 | FITS | FITS |

**Observation:** All five sample texts fit within both context windows. The synthetic page has the highest token count at 841 tokens, using approximately 10.266% of the 8K context and 0.642% of the 128K context.

**Note:** These are configurable comparison scenarios, not guarantees that every model supports these context sizes. Actual model context limits must be checked against provider documentation.

### 2.5 Model Recommendations

The project provides example recommendations for two business scenarios.

#### Public Customer-Support Bot

- **Example recommendation:** GPT-6 Luna
- Deployment: Hosted API

**Reasons:**

1. Hosted API avoids managing model-serving infrastructure.
2. API integration can connect the model to customer-support systems.
3. Tool calling can support ticket lookup and order tracking.
4. Usage can be estimated with configurable pricing assumptions.
5. Knowledge-base integration can support retrieval-augmented responses.

**Considerations:**

- Verify current provider pricing.
- Review data privacy and compliance requirements.
- Evaluate response quality, latency and availability.

#### Private On-Premise Tool

- **Example recommendation:** Meta Llama 4 Scout
- Deployment: Self-managed infrastructure

**Reasons:**

1. Open-weight availability supports organization-controlled deployment.
2. Allows customization subject to the applicable model license.
3. Supports multimodal text and image understanding.
4. Can reduce dependence on external model API providers.
5. Can be deployed within controlled infrastructure.

**Considerations:**

- Requires suitable compute and GPU infrastructure.
- The organization must manage security and model updates.
- Review model licensing and hardware requirements.

These recommendations are examples based on the project's selected scenarios, not universal rankings of model quality.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Tabular data processing |
| Tiktoken | Token counting |
| Pytest | Automated testing |
| Pytest-Cov | Code coverage measurement |
| JSON | Structured result storage |
| CSV | Tabular result storage |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Development environment |

---

## 4. Project Architecture

The application is organized into separate Python modules to make the code easier to understand, maintain and test.

```text
Models-Tokens-and-Cost/
|
|-- main.py
|
|-- src/
|   |-- __init__.py
|   |-- model_comparison.py
|   |-- token_counter.py
|   |-- cost_estimator.py
|   |-- context_checker.py
|   |-- recommendations.py
|
|-- tests/
|   |-- test_context_checker.py
|   |-- test_cost_estimator.py
|   |-- test_entry_points.py
|   |-- test_model_comparison.py
|   |-- test_recommendations.py
|   |-- test_token_counter.py
|
|-- results/
|   |-- token_results.csv
|   |-- context_results.csv
|   |-- cost_results.json
|
|-- .gitignore
|-- requirements.txt
|-- README.md
```

### Module Description

| File | Responsibility |
|---|---|
| `main.py` | Runs the complete application |
| `model_comparison.py` | Displays LLM family comparisons |
| `token_counter.py` | Counts words and tokens |
| `cost_estimator.py` | Calculates estimated LLM costs |
| `context_checker.py` | Evaluates context-window usage |
| `recommendations.py` | Displays deployment recommendations |
| `test_context_checker.py` | Tests context validation and calculations |
| `test_cost_estimator.py` | Tests cost calculations and input validation |
| `test_entry_points.py` | Tests application entry points |
| `test_model_comparison.py` | Tests model comparison functionality |
| `test_recommendations.py` | Tests recommendation output |
| `test_token_counter.py` | Tests token counting |

---

## 5. Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- Visual Studio Code (recommended)
- Windows PowerShell or another terminal

### Step 1: Clone the Repository

```bash
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost.git
```

### Step 2: Navigate to the Project

```bash
cd Week4_Assessment-Task-1-Models-Tokens-and-Cost
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python main.py
```

The application executes the following operations:

1. LLM family comparison.
2. Token counting.
3. Cost estimation.
4. Context-window checking.
5. Model recommendations.

Results are saved in the `results/` directory.

---

## 6. Requirements

The project dependencies are maintained in `requirements.txt`.

```text
tiktoken>=0.8.0
pandas>=2.2.0
pytest>=8.3.0
pytest-cov>=7.1.0
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 7. Running Tests

The project uses pytest to validate individual modules and application entry points.

### Run All Tests

```bash
python -m pytest -v
```

### Run Individual Test Modules

Context checker:

```bash
python -m pytest tests/test_context_checker.py -v
```

Cost estimator:

```bash
python -m pytest tests/test_cost_estimator.py -v
```

Token counter:

```bash
python -m pytest tests/test_token_counter.py -v
```

Model comparison:

```bash
python -m pytest tests/test_model_comparison.py -v
```

Recommendations:

```bash
python -m pytest tests/test_recommendations.py -v
```

---

## 8. Test Results and Code Coverage

The completed automated test execution produced the following results:

| Metric | Result |
|---|---:|
| Total tests | 46 |
| Passed | 46 |
| Failed | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Missing statements | 0 |
| Partial branches | 0 |

### Coverage by Module

| Module | Coverage |
|---|---:|
| `context_checker.py` | 100% |
| `cost_estimator.py` | 100% |
| `model_comparison.py` | 100% |
| `recommendations.py` | 100% |
| `token_counter.py` | 100% |
| **Overall** | **100%** |

### Generate Terminal Coverage Report

```bash
python -m pytest --cov=src --cov-branch --cov-report=term-missing
```

### Generate HTML Coverage Report

```bash
python -m pytest --cov=src --cov-branch --cov-report=html
```

Open the generated HTML report:

```powershell
Start-Process .\htmlcov\index.html
```

The HTML report provides detailed coverage information for individual source files and lines.

**Verified result:** 46 tests passed with 100% statement and branch coverage in the completed test run.

---

## 9. Output Files

The application saves its results in the `results/` directory.

### token_results.csv

Contains token-counting results, including:

- Text type.
- Word count.
- Token count.
- Words-per-token ratio.

### context_results.csv

Contains context-window evaluation results, including:

- Text type.
- Token count.
- Context fit status.
- Context usage percentage.
- Remaining token capacity.

### cost_results.json

Contains the calculated cost information, including:

- Input and output token usage.
- Per-chat cost.
- Daily usage and cost.
- Monthly usage and cost.

The generated output files can be opened using spreadsheet software or a text editor.

---

## 10. Limitations

1. Token counts depend on the selected tokenizer. The `cl100k_base` encoding may differ from the tokenizer used by a particular production model.
2. The pricing values are illustrative and should not be treated as actual provider billing rates.
3. Model specifications and context-window capabilities may change over time.
4. The context checker uses configurable comparison scenarios rather than automatically retrieving actual model limits.
5. Recommendations are based on predefined business scenarios and do not replace practical model evaluation.
6. Actual deployment costs can include infrastructure, GPU resources, storage, monitoring, network usage and other operational expenses.
7. The project performs local calculations and comparisons; it does not make live LLM API calls.

---

## 11. Fairness, Privacy and Responsible AI

Responsible AI considerations are important when selecting and deploying LLMs.

- Avoid sending confidential customer or business information to external services without appropriate authorization.
- Review provider data-retention and privacy policies.
- Evaluate models for accuracy, reliability and potential bias.
- Do not treat model recommendations as guaranteed performance results.
- Keep human oversight for important business decisions.
- Review open-weight model licensing before deployment.
- Verify model specifications and pricing from official provider documentation.

---

## 12. Future Improvements

Potential enhancements include:

- Integrating live provider pricing information.
- Supporting multiple tokenizer families.
- Adding model-specific context-window validation.
- Comparing actual API usage and estimated costs.
- Adding graphical charts for token and cost analysis.
- Supporting configurable monthly usage scenarios.
- Introducing a Streamlit dashboard.
- Adding automated model benchmark comparisons.

---

## 13. Conclusion

The Models, Tokens and Cost Analysis project demonstrates how LLM selection, tokenization, context-window capacity and cost estimation affect the design of AI applications.

The project provides a modular Python implementation for comparing model families, measuring token usage, estimating expenses and evaluating deployment scenarios.

Automated testing validates the core functionality, with the completed test run achieving:

- 46 successful tests.
- 100% statement coverage.
- 100% branch coverage.

The project establishes a foundation for understanding and planning the practical use of Large Language Models in business applications.

---

## 14. Repository Information

**GitHub Repository:**

https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost

**Branch:** `main`

**Project:** Models, Tokens and Cost Analysis

**Status:** Completed

---

*Developed as part of the Week 4 AI / Prompt Engineering assessment.*