"""
Task-specific modules for different domains.
"""

# fad/tasks/__init__.py
from fad.tasks.classification import ClassificationTask
from fad.tasks.detection import DetectionTask
from fad.tasks.nlp import NLPTask

__all__ = [
    "ClassificationTask",
    "DetectionTask",
    "NLPTask",
]
