"""
Loss functions for knowledge distillation.
"""

# fad/losses/__init__.py
from fad.losses.attention_transfer import AttentionTransferLoss
from fad.losses.contrastive_distillation import ContrastiveDistillationLoss
from fad.losses.fad_loss import FADLoss
from fad.losses.generative_distillation import (
    DiffusionDistillationLoss,
    GANDistillationLoss,
    GenerativeDistillationLoss,
    VAEDistillationLoss,
)
from fad.losses.kd_logits import LogitsKDLoss
from fad.losses.variational_divergence import (
    MetaOptimizedParameters,
    VariationalDivergenceFunctional,
)

__all__ = [
    "FADLoss",
    "LogitsKDLoss",
    "VariationalDivergenceFunctional",
    "MetaOptimizedParameters",
    "AttentionTransferLoss",
    "ContrastiveDistillationLoss",
    "GenerativeDistillationLoss",
    "VAEDistillationLoss",
    "GANDistillationLoss",
    "DiffusionDistillationLoss",
]
