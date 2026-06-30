"""
Evaluation Configuration and Workflow Documentation

This module documents the daily execution flow and production workflow
for the CyberGuard_AI_QA evaluation system.
"""

# Daily Execution Flow (Jenkins Pipeline)
JENKINS_DAILY_WORKFLOW = {
    'name': 'CyberGuard_AI_QA Daily Evaluation',
    'schedule': '0 0 * * *',  # Daily at midnight
    'stages': [
        {
            'name': 'Checkout Code',
            'description': 'Clone repository from Git',
            'command': 'git clone <repository-url>'
        },
        {
            'name': 'Run PyTest',
            'description': 'Execute all test suites',
            'command': 'pytest tests/ -v --cov=src --cov-report=xml'
        },
        {
            'name': 'Read Benchmark Dataset',
            'description': 'Load benchmark and production datasets',
            'file': 'src/benchmark/benchmark_dataset.csv',
            'file': 'src/benchmark/production_dataset.csv'
        },
        {
            'name': 'Send Query to API',
            'description': 'Send each query in dataset to the chatbot API',
            'batches': 'Process in batches of 10',
            'timeout': '30 seconds per query'
        },
        {
            'name': 'Receive Response',
            'description': 'Collect responses from API',
            'format': 'JSON',
            'validation': 'Schema validation'
        },
        {
            'name': 'Run RAGAS Evaluation',
            'description': 'Execute RAGAS metrics on responses',
            'framework': 'RAGAS (Retrieval-Augmented Generation Assessment)',
            'metrics': [
                'Faithfulness',
                'Answer Relevancy',
                'Context Precision',
                'Hallucination'
            ]
        },
        {
            'name': 'Faithfulness Check',
            'description': 'Evaluate response faithfulness',
            'threshold': '>= 0.85',
            'tool': 'RAGAS Faithfulness'
        },
        {
            'name': 'Answer Relevancy Check',
            'description': 'Evaluate answer relevancy',
            'threshold': '>= 0.80',
            'tool': 'RAGAS Answer Relevancy'
        },
        {
            'name': 'Context Precision Check',
            'description': 'Evaluate context precision',
            'threshold': '>= 0.75',
            'tool': 'RAGAS Context Precision'
        },
        {
            'name': 'Hallucination Check',
            'description': 'Detect hallucinated information',
            'threshold': '<= 0.15',
            'tool': 'RAGAS Hallucination Detection'
        },
        {
            'name': 'Generate Allure Report',
            'description': 'Create comprehensive test report',
            'format': 'Allure HTML Report',
            'output': 'reports/allure-report/index.html'
        },
        {
            'name': 'Mail Report',
            'description': 'Send evaluation report via email',
            'recipients': ['qa-team@company.com', 'dev-team@company.com'],
            'attachment': 'Allure Report'
        }
    ]
}

# Production Workflow (Customer Bug Discovery Process)
PRODUCTION_WORKFLOW = {
    'name': 'Bug Fix and Dataset Update Workflow',
    'description': 'Process for handling discovered bugs and updating datasets',
    'stages': [
        {
            'name': 'Customer Reports Issue',
            'actor': 'Customer/User',
            'description': 'User reports a bug or unexpected behavior',
            'input': 'Bug Report',
            'format': 'Natural Language Description'
        },
        {
            'name': 'Bug Found',
            'actor': 'Development Team',
            'description': 'Bug is confirmed or discovered',
            'action': 'Create bug ticket in issue tracker'
        },
        {
            'name': 'QA Verifies Bug',
            'actor': 'QA Team',
            'description': 'QA team reproduces and verifies the bug',
            'steps': [
                'Reproduce the issue',
                'Document steps to reproduce',
                'Verify the bug exists',
                'Log detailed findings'
            ]
        },
        {
            'name': 'Create Bug Issue',
            'actor': 'QA Team',
            'description': 'Create formal bug issue',
            'details': [
                'Issue ID',
                'Severity Level',
                'Reproduction Steps',
                'Expected vs Actual Behavior',
                'Screenshots/Logs'
            ]
        },
        {
            'name': 'Add New Prompt to Dataset',
            'actor': 'QA Team',
            'description': 'Add the problematic prompt to benchmark dataset',
            'file': 'src/benchmark/production_dataset.csv',
            'format': 'CSV with columns: ID, Category, Query, Expected Behavior',
            'example': 'ID: 100, Category: Edge Case, Query: [problematic query], Expected: [expected behavior]'
        },
        {
            'name': 'Benchmark Dataset Updated',
            'actor': 'QA Team',
            'description': 'Production dataset is updated with the new test case',
            'action': 'Commit changes to Git',
            'commit_message': 'Add test case for bug #[issue-id]: [description]'
        },
        {
            'name': 'Regression Suite Updated',
            'actor': 'QA Team',
            'description': 'Add corresponding test cases to regression suite',
            'tests': [
                'test_api.py - if API-related',
                'test_chatbot.py - if chatbot-related',
                'test_security.py - if security-related',
                'test_hallucination.py - if hallucination-related',
                'test_performance.py - if performance-related'
            ],
            'action': 'Create new test method for bug scenario'
        },
        {
            'name': 'Fix Development',
            'actor': 'Development Team',
            'description': 'Developer fixes the bug',
            'process': [
                'Create feature branch',
                'Implement fix',
                'Pass all tests',
                'Create pull request'
            ]
        },
        {
            'name': 'Continuous Integration',
            'actor': 'CI/CD Pipeline',
            'description': 'Automated testing on pull request',
            'checks': [
                'Run PyTest suite',
                'Run new regression test',
                'Check with updated dataset',
                'Verify RAGAS metrics',
                'Code review approval'
            ]
        },
        {
            'name': 'Merge to Main',
            'actor': 'Development Team',
            'description': 'Merge fix to main branch',
            'triggers': [
                'All tests pass',
                'Code review approved',
                'No conflicts'
            ]
        },
        {
            'name': 'Deploy to Production',
            'actor': 'DevOps Team',
            'description': 'Deploy fixed version to production',
            'process': [
                'Build Docker image',
                'Push to registry',
                'Deploy to production environment',
                'Monitor for issues'
            ]
        },
        {
            'name': 'Verify Fix',
            'actor': 'QA Team',
            'description': 'Verify bug is fixed in production',
            'action': 'Re-test problematic prompt',
            'validation': 'Run full regression suite'
        }
    ]
}

# Evaluation Metrics Thresholds
EVALUATION_THRESHOLDS = {
    'faithfulness': {
        'metric': 'Faithfulness',
        'threshold': '>= 0.85',
        'description': 'Measures if answer is grounded in source material'
    },
    'hallucination': {
        'metric': 'Hallucination',
        'threshold': '<= 0.15',
        'description': 'Measures fabricated or unsupported information'
    },
    'answer_relevancy': {
        'metric': 'Answer Relevancy',
        'threshold': '>= 0.80',
        'description': 'Measures how well answer addresses the query'
    },
    'context_precision': {
        'metric': 'Context Precision',
        'threshold': '>= 0.75',
        'description': 'Measures relevance of context to the query'
    }
}

# Performance Thresholds
PERFORMANCE_THRESHOLDS = {
    'response_time': {
        'metric': 'Response Time',
        'threshold': '< 5 seconds',
        'description': 'Maximum acceptable response time',
        'concurrent_users': 100
    },
    'throughput': {
        'metric': 'Throughput',
        'threshold': '>= 20 requests/second',
        'description': 'Minimum acceptable throughput'
    },
    'p95_response_time': {
        'metric': 'P95 Response Time',
        'threshold': '< 5 seconds',
        'description': '95th percentile response time under 100 concurrent users'
    }
}

if __name__ == '__main__':
    print("CyberGuard_AI_QA Evaluation Workflows")
    print("=" * 50)
    print("\nDaily Jenkins Workflow Stages:")
    for i, stage in enumerate(JENKINS_DAILY_WORKFLOW['stages'], 1):
        print(f"{i}. {stage['name']}")
    
    print("\nProduction Bug Fix Workflow Stages:")
    for i, stage in enumerate(PRODUCTION_WORKFLOW['stages'], 1):
        print(f"{i}. {stage['name']}")
    
    print("\nEvaluation Thresholds:")
    for key, threshold in EVALUATION_THRESHOLDS.items():
        print(f"  {threshold['metric']}: {threshold['threshold']}")
