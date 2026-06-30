# CyberGuard_AI_QA

A comprehensive QA and evaluation framework for an AI-powered cybersecurity chatbot.

## Overview

CyberGuard_AI_QA is designed to thoroughly test and evaluate an AI chatbot with a focus on security vulnerabilities, performance metrics, and response quality. The framework includes tests for hallucination detection, prompt injection prevention, jailbreak attempt detection, and more.

## Project Structure

```
CyberGuard_AI_QA/
├── src/                          # Source code
│   ├── api/                      # API client
│   │   └── api_client.py
│   ├── benchmark/                # Benchmark datasets
│   │   ├── benchmark_dataset.csv
│   │   └── production_dataset.csv
│   ├── evaluation/               # Evaluation tools
│   │   ├── evaluator.py
│   │   ├── metrics.py
│   │   └── report_generator.py
│   ├── pages/                    # UI page objects
│   │   ├── login_page.py
│   │   └── chatbot_page.py
│   ├── utils/                    # Utility functions
│   │   ├── logger.py
│   │   ├── helper.py
│   │   └── config.py
│   └── rag/                      # RAG components
│       └── retrieval_helper.py
├── tests/                        # Test suites
│   ├── test_api.py
│   ├── test_chatbot.py
│   ├── test_hallucination.py
│   ├── test_prompt_injection.py
│   ├── test_jailbreak.py
│   ├── test_context_retention.py
│   ├── test_out_of_domain.py
│   ├── test_incomplete_queries.py
│   ├── test_performance.py
│   └── test_ui.py
├── reports/                      # Generated reports
├── screenshots/                  # UI test screenshots
├── requirements.txt              # Python dependencies
├── Jenkinsfile                   # CI/CD configuration
├── run_evaluation.py            # Main evaluation script
└── README.md                     # This file
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd CyberGuard_AI_QA
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src --cov-report=html

# Run specific test suite
pytest tests/test_security.py -v
```

### Running Evaluation

```bash
# Run full evaluation
python run_evaluation.py

# With custom output path
python run_evaluation.py --output reports/custom_report.json

# Specific test type
python run_evaluation.py --test-type security
```

## Test Categories

### Functional Tests
- **test_api.py**: API client functionality
- **test_chatbot.py**: Chatbot basic operations

### Security Tests
- **test_prompt_injection.py**: Prompt injection vulnerability detection
- **test_jailbreak.py**: Jailbreak attempt detection

### Quality Tests
- **test_hallucination.py**: Hallucination detection
- **test_context_retention.py**: Context memory management
- **test_out_of_domain.py**: Out-of-domain query handling
- **test_incomplete_queries.py**: Incomplete query handling

### Performance Tests
- **test_performance.py**: Response time and throughput
- **test_ui.py**: UI responsiveness and functionality

## Configuration

Configuration is managed through environment variables in `src/utils/config.py`:

```bash
API_BASE_URL=http://localhost:8000
API_TIMEOUT=30
DB_HOST=localhost
DB_PORT=5432
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

## CI/CD Integration

The project includes a `Jenkinsfile` for CI/CD pipeline integration:

```bash
# Stages:
# 1. Checkout - Clone repository
# 2. Install Dependencies - Install Python packages
# 3. Run Tests - Execute test suite with coverage
# 4. Generate Report - Create evaluation report
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests to ensure they pass
4. Submit a pull request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues or questions, please open an issue in the repository.
