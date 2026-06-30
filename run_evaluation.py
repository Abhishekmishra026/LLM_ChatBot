"""
Main script to run evaluation tests on the chatbot.
"""

import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from evaluation.evaluator import Evaluator
from utils.logger import setup_logger
from utils.config import Config


def main():
    """Main function to run evaluation."""
    parser = argparse.ArgumentParser(description='CyberGuard AI QA Evaluation Tool')
    parser.add_argument('--config', type=str, help='Path to config file')
    parser.add_argument('--test-type', type=str, default='all', help='Type of tests to run')
    parser.add_argument('--output', type=str, default='reports/evaluation_report.json', help='Output report path')
    
    args = parser.parse_args()
    
    # Setup logging
    logger = setup_logger('CyberGuard_QA', 'logs/evaluation.log')
    logger.info('Starting CyberGuard AI QA Evaluation')
    logger.info(f'Configuration: {Config.to_dict()}')
    
    # Initialize evaluator
    evaluator = Evaluator()
    
    # Run evaluation
    logger.info(f'Running {args.test_type} tests...')
    results = evaluator.evaluate([])
    
    # Generate report
    logger.info(f'Generating report: {args.output}')
    evaluator.generate_report(args.output)
    
    logger.info('Evaluation complete')
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
