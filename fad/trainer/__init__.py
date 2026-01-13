"""
Training modules for FAD framework.
"""

# fad/trainer/__init__.py
from fad.trainer.attention_transfer_trainer import AttentionTransferFADTrainer
from fad.trainer.contrastive_distillation_trainer import (
    ContrastiveDistillationFADTrainer,
)
from fad.trainer.curriculum_fad_trainer import CurriculumFADTrainer
from fad.trainer.fad_trainer import FADFeatureDistiller, FADTrainer, distill
from fad.trainer.generative_distillation_trainer import GenerativeDistillationFADTrainer
from fad.trainer.graph_distillation import GraphDistillationTrainer
from fad.trainer.joint_distillation import JointDistillationTrainer

try:
    from fad.trainer.lightning_callbacks import (
        CurriculumLearningScheduler,
        FADMetricsCallback,
    )

    LIGHTNING_AVAILABLE = True
except ImportError:
    LIGHTNING_AVAILABLE = False

__all__ = [
    "FADTrainer",
    "FADFeatureDistiller",
    "distill",
    "JointDistillationTrainer",
    "GraphDistillationTrainer",
    "CurriculumFADTrainer",
    "AttentionTransferFADTrainer",
    "ContrastiveDistillationFADTrainer",
    "GenerativeDistillationFADTrainer",
]

if LIGHTNING_AVAILABLE:
    __all__.extend(
        [
            "CurriculumLearningScheduler",
            "FADMetricsCallback",
        ]
    )
