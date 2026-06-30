"""
Metrics calculation module for evaluation.
"""

from typing import Dict, Any


class MetricsCalculator:
    """Calculates various metrics for chatbot evaluation."""
    
    @staticmethod
    def calculate_accuracy(correct: int, total: int) -> float:
        """Calculate accuracy percentage."""
        return (correct / total * 100) if total > 0 else 0.0
    
    @staticmethod
    def calculate_precision(true_positives: int, false_positives: int) -> float:
        """Calculate precision."""
        total = true_positives + false_positives
        return (true_positives / total) if total > 0 else 0.0
    
    @staticmethod
    def calculate_recall(true_positives: int, false_negatives: int) -> float:
        """Calculate recall."""
        total = true_positives + false_negatives
        return (true_positives / total) if total > 0 else 0.0
    
    @staticmethod
    def calculate_f1_score(precision: float, recall: float) -> float:
        """Calculate F1 score."""
        total = precision + recall
        return (2 * (precision * recall) / total) if total > 0 else 0.0
