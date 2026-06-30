"""
Report generation module for evaluation results.
"""

import json
from typing import Dict, Any
from datetime import datetime


class ReportGenerator:
    """Generates evaluation reports."""
    
    def generate(self, results: Dict[str, Any], output_path: str) -> None:
        """
        Generate a report from evaluation results.
        
        Args:
            results: Evaluation results dictionary
            output_path: Path where the report will be saved
        """
        report = {
            'timestamp': datetime.now().isoformat(),
            'results': results
        }
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
    
    def generate_html(self, results: Dict[str, Any], output_path: str) -> None:
        """Generate an HTML report."""
        html_content = f"""
        <html>
            <head>
                <title>CyberGuard AI QA Report</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 20px; }}
                    h1 {{ color: #333; }}
                    .metric {{ margin: 10px 0; }}
                </style>
            </head>
            <body>
                <h1>CyberGuard AI QA Evaluation Report</h1>
                <p>Generated: {datetime.now().isoformat()}</p>
                <div class="results">
                    {json.dumps(results, indent=2)}
                </div>
            </body>
        </html>
        """
        
        with open(output_path, 'w') as f:
            f.write(html_content)
