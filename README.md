# Models, Tokens and Cost – LLM Evaluation

## 1. Project Overview

This project compares major Large Language Model (LLM) families, analyzes token consumption for different text types, estimates API usage costs, and checks whether text samples fit within different context-window limits.

The project is developed using Python and includes automated testing with Pytest to validate the implementation.

The main objective is to understand how different LLM families compare and how token usage affects application costs and deployment decisions.

## 2. Project Objectives

- Compare GPT, Claude, Llama, and Gemini model families.
- Identify model owners, weight availability, context windows, and strengths.
- Count tokens for five different text samples using `tiktoken`.
- Calculate words-per-token ratios.
- Estimate daily and monthly API costs.
- Check text compatibility with 8K and 128K context windows.
- Recommend models for public customer-support and private on-premise applications.
- Implement input validation and error handling.
- Write automated unit tests using Pytest.
- Measure and improve code coverage.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language used for development |
| Pandas | Data processing and comparison tables |
| tiktoken | Token counting |
| Pytest | Automated unit testing |
| pytest-cov | Test coverage measurement |
| JSON | Cost result storage |
| CSV | Token and context result storage |
| Git | Version control |
| GitHub | Source code hosting |

## 4. Project Structure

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
│   ├── test_entry_points.py
│   ├── test_model_comparison.py
│   ├── test_recommendations.py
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

## 5. LLM Family Comparison

The project compares four major LLM families.

| Model Family | Owner | Weight Availability | Strengths |
|---|---|---|---|
| GPT | OpenAI | Closed | API integration, tool calling, cost efficiency |
| Claude | Anthropic | Closed | Long-context analysis, coding, reasoning |
| Llama | Meta | Open-weight | Local deployment, customization, multimodal AI |
| Gemini | Google | Closed | Multimodal processing, coding, agentic workflows |

### Representative Models Configured

| Family | Representative Model | Context Window Recorded |
|---|---|---:|
| GPT | GPT-6 Luna | 1,050,000 tokens |
| Claude | Claude Opus 5.5 | 1,000,000 tokens |
| Llama | Llama 4 Scout | 10M advertised; 256K trained |
| Gemini | Gemini 3.8 Flash | 1,048,576 tokens |

**Important:** These are the values configured in the project source code. Model names, IDs, context limits, and availability must be checked against current official documentation before being treated as verified specifications. In particular, the GPT-6 Luna model ID and its associated public documentation and pricing have not been independently verified.

### Official documentation references

- [OpenAI Models](https://developers.openai.com/api/docs/models/)
- [Anthropic Models](https://platform.claude.com/docs/en/models/overview)
- [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)
- [Google Gemini Models](https://ai.google.dev/gemini-api/docs/models)

## 6. Token Counting

The `token_counter.py` module uses the `tiktoken` library with the `cl100k_base` encoding.

Five sample text types are analyzed:

1. Sentence
2. Paragraph
3. Synthetic Page
4. JSON
5. Tamil

For each sample, the program calculates:

- Word count
- Token count
- Words-per-token ratio

### Formula

```text
Words Per Token = Number of Words / Number of Tokens
```

Word count is calculated using whitespace-separated units. This is an approximation, particularly for multilingual text and structured JSON.

### Actual Token Counting Results

| Text Type | Words | Tokens | Words Per Token |
|---|---:|---:|---:|
| Sentence | 12 | 14 | 0.857 |
| Paragraph | 37 | 43 | 0.860 |
| Synthetic Page | 740 | 841 | 0.880 |
| JSON | 14 | 41 | 0.341 |
| Tamil | 6 | 72 | 0.083 |

### Observations

- The sentence and paragraph have similar words-per-token ratios.
- The synthetic page contains more tokens because it repeats a sample passage 20 times.
- JSON produces more tokens relative to whitespace-separated word count because of structural characters and formatting.
- The Tamil sample has a lower words-per-token ratio with the selected tokenizer.
- Tokenization varies across languages and model families.

**Tokenizer limitation:** `cl100k_base` is a GPT-oriented tokenizer. The counts are not guaranteed to match Claude, Llama, or Gemini tokenization.

Results are saved to:

`results/token_results.csv`

## 7. API Cost Estimation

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

The prices are illustrative values configured in the project. They are not verified current provider pricing.

### Daily Calculation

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

### Monthly Calculation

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

### Actual Cost Results

| Metric | Result |
|---|---:|
| Daily input tokens | 1,500,000 |
| Daily output tokens | 400,000 |
| Monthly input tokens | 45,000,000 |
| Monthly output tokens | 12,000,000 |
| Daily estimated cost | $0.35 |
| Monthly estimated cost | $10.50 |

The cost estimator validates token counts, input types, prices, and calculation days.

Results are saved to:

`results/cost_results.json`

## 8. Context Window Checking

The `context_checker.py` module checks whether each sample text fits within two configured context-window limits.

| Context Window | Token Limit |
|---|---:|
| 8K | 8,192 |
| 128K | 131,072 |

The program returns:

- `FITS` – The text is within the configured context limit.
- `EXCEEDS` – The text exceeds the configured context limit.

### Actual Context Checking Results

| Text Type | Tokens | 8K Context | 128K Context |
|---|---:|---|---|
| Sentence | 14 | FITS | FITS |
| Paragraph | 43 | FITS | FITS |
| Synthetic Page | 841 | FITS | FITS |
| JSON | 41 | FITS | FITS |
| Tamil | 72 | FITS | FITS |

**Observation:** All five sample texts fit within both configured context windows.

Results are saved to:

`results/context_results.csv`

## 9. Model Recommendations

### A. Public Customer-Support Bot

**Recommended approach: Hosted GPT API**

1. A hosted API avoids managing model-serving infrastructure.
2. It can support high-volume customer interactions.
3. Function calling can integrate with business applications.
4. Token-based pricing makes usage estimation possible.
5. It can connect with company knowledge bases and customer-support systems.

The final model should be selected after verifying current pricing, availability, performance, and business requirements.

### B. Private On-Premise Tool

**Recommended approach: Meta Llama 4 Scout**

1. Downloadable weights enable organization-controlled deployment.
2. It allows customization under the applicable model license.
3. It supports multimodal text and image understanding.
4. It reduces dependence on external model API providers.
5. It requires suitable GPU infrastructure and security controls.

On-premise deployment should be evaluated based on hardware, licensing, privacy, and operating costs.

## 10. Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- Visual Studio Code or another Python IDE
- Internet connection for installing dependencies

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost.git
```

### Step 2: Navigate to the project directory

```bash
cd Week4_Assessment-Task-1-Models-Tokens-and-Cost
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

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

The application executes all five main project sections:

1. LLM family comparison.
2. Token counting.
3. API cost estimation.
4. Context-window checking.
5. Model recommendations.

Generated results are stored in the `results/` directory.

## 11. Automated Testing

The project uses Pytest to validate the main functions and standalone execution paths.

### Run all tests

```bash
python -m pytest -v
```

### Run tests with coverage

```bash
python -m pytest --cov=src --cov-report=term-missing
```

### Test Coverage Results

**Latest verified execution:**

```text
collected 28 items

28 passed in 1.98s
```

### Coverage Report

| Module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| `__init__.py` | 0 | 0 | 100% |
| `context_checker.py` | 17 | 0 | 100% |
| `cost_estimator.py` | 50 | 0 | 100% |
| `model_comparison.py` | 11 | 0 | 100% |
| `recommendations.py` | 12 | 0 | 100% |
| `token_counter.py` | 26 | 0 | 100% |
| **TOTAL** | **116** | **0** | **100%** |

### Testing Highlights

The automated tests cover:

- Token counting and word counting.
- Empty text handling.
- Invalid text input.
- Five sample text types.
- Cost calculation.
- Monthly usage calculation.
- Negative token validation.
- Invalid token types.
- Negative and invalid prices.
- Infinite and NaN price validation.
- Zero calculation-day validation.
- Model comparison data.
- Model family presence.
- Recommendation output.
- Standalone execution of all five source modules.

The `test_entry_points.py` module verifies that each source module executes successfully as a standalone script.

**Coverage note:** The reported 100% is statement coverage for the `src` package. It does not mean every possible input, branch, or real-world scenario has been tested.

## 12. Error Handling and Validation

The cost estimator validates:

- Token counts must be non-negative integers.
- Boolean values are not accepted as token counts.
- Prices must be numeric.
- Prices cannot be negative.
- Prices must be finite numbers.
- Calculation days must be a positive integer.

The token counter validates that its input is a string.

These checks help prevent invalid values from producing misleading results.

## 13. Limitations

1. Token counts use `cl100k_base`, which may differ from other model tokenizers.
2. Words-per-token is an approximate metric.
3. The synthetic page is created by repeating a sample passage 20 times.
4. API cost estimates depend on configured input and output prices.
5. Actual provider pricing may change.
6. Model names and context-window specifications must be verified.
7. Model comparisons are not based on live benchmark testing.
8. The project does not make actual LLM API calls.
9. On-premise model deployment requires suitable hardware and infrastructure.
10. Statement coverage does not guarantee complete functional correctness.

## 14. Fairness and Responsible AI

LLM deployment should consider fairness, privacy, security, and reliability.

- Model outputs can contain incorrect or biased information.
- Language performance may vary between languages.
- Sensitive personal and business information should be protected.
- Human review should be used for high-impact decisions.
- Models should be evaluated using representative datasets.
- Model licensing and deployment requirements should be checked before implementation.

The recommendations in this project are technical starting points, not guarantees of model suitability.

## 15. Future Improvements

- Verify and update model names, IDs, and official documentation links.
- Use verified provider pricing instead of illustrative fixed prices.
- Add model-specific tokenizers.
- Add tests for more edge cases and failure scenarios.
- Measure branch coverage in addition to statement coverage.
- Compare actual model response quality and latency.
- Add charts for token consumption and cost analysis.
- Add larger multilingual text samples.
- Add automated GitHub Actions testing.
- Add configurable context-window limits.

## 16. Author and GitHub Repository

**GitHub Profile:** [kalyanasundar66](https://github.com/kalyanasundar66)

**Project Repository:** [Week 4 Assessment – Task 1: Models, Tokens and Cost](https://github.com/kalyanasundar66/Week4_Assessment-Task-1-Models-Tokens-and-Cost)

**Primary Technologies:** Python, Pandas, tiktoken, Pytest.

---

## 17. Project Completion Summary

| Requirement | Status |
|---|---|
| LLM family comparison | Completed |
| Token counting for five text samples | Completed |
| API cost estimation | Completed |
| 8K and 128K context checking | Completed |
| Public and private model recommendations | Completed |
| Automated unit tests | 28 passed |
| Test coverage measurement | 100% statement coverage |
| CSV and JSON result generation | Completed |
| GitHub push | Completed |

**Final Project Status:** All five application modules execute successfully. All 28 automated tests passed, and the latest coverage report shows 100% statement coverage across the `src` package.