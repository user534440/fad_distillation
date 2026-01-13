"""
Model wrappers and adapters for FAD framework.
"""

# fad/models/__init__.py
from fad.models.student_wrapper import StudentWrapper
from fad.models.teacher_wrapper import TeacherWrapper

try:
    from fad.models.hf_adapters import (
        TrajectoryAlignmentAdapter,
        ViTAdapter,
        ResNetAdapter,
        CLIPViTAdapter,
        LLaVAAdapter,
        ImageBindAdapter,
        create_hf_adapter,
    )

    HF_ADAPTERS_AVAILABLE = True
except ImportError:
    HF_ADAPTERS_AVAILABLE = False

__all__ = [
    "TeacherWrapper",
    "StudentWrapper",
]

if HF_ADAPTERS_AVAILABLE:
    __all__.extend(
        [
            "TrajectoryAlignmentAdapter",
            "ViTAdapter",
            "ResNetAdapter",
            "CLIPViTAdapter",
            "LLaVAAdapter",
            "ImageBindAdapter",
            "create_hf_adapter",
        ]
    )
