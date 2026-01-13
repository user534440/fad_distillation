"""
FAD: Flow-Aligned Knowledge Distillation
"""

# fad/__init__.py
__version__ = "1.0.0"

from fad.flows import (
    compute_dalign,
    compute_fad_loss_integrated,
    compute_layerwise_flow_divergence,
    selective_flow_alignment,
)
from fad.losses.fad_loss import FADLoss
from fad.losses.kd_logits import LogitsKDLoss
from fad.models.student_wrapper import StudentWrapper
from fad.models.teacher_wrapper import TeacherWrapper
from fad.trainer.curriculum_fad_trainer import CurriculumFADTrainer
from fad.trainer.fad_distillation import fad_distillation
from fad.trainer.fad_trainer import FADTrainer
from fad.trainer.joint_distillation import JointDistillationTrainer
from fad.utils import (
    adapt_distillation_targets,
    calibrate_distillation_weights,
    compute_capacity_alignment_score,
    compute_information_sensitivity,
    compute_task_driven_fidelity,
    select_best_student_architecture,
)

__all__ = [
    "__version__",
    "FADTrainer",
    "fad_distillation",
    "JointDistillationTrainer",
    "CurriculumFADTrainer",
    "FADLoss",
    "LogitsKDLoss",
    "TeacherWrapper",
    "StudentWrapper",
    "compute_dalign",
    "compute_fad_loss_integrated",
    "compute_layerwise_flow_divergence",
    "selective_flow_alignment",
    "select_best_student_architecture",
    "compute_information_sensitivity",
    "compute_capacity_alignment_score",
    "calibrate_distillation_weights",
    "compute_task_driven_fidelity",
    "adapt_distillation_targets",
]
