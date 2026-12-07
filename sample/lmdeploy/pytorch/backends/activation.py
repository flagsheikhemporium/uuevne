# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
# Copyright (c) OpenMMLab. All rights reserved.
from abc import ABC, abstractmethod


class SiluAndMulImpl(ABC):
    """Silu + multiple residual fused implementation."""

    @abstractmethod
    def forward(self, x):
        """forward."""
        raise NotImplementedError


class SiluAndMulBuilder(ABC):
    """Silu and mul implementation builder."""

    @staticmethod
    @abstractmethod
    def build(inplace: bool = False):
        """build."""
        raise NotImplementedError


class GeluAndMulImpl(ABC):
    """Gelu + multiple residual fused implementation."""

    @abstractmethod
    def forward(self, x):
        """forward."""
        raise NotImplementedError


class GeluAndMulBuilder(ABC):
    """Gelu and mul implementation builder."""

    @staticmethod
    @abstractmethod
    def build(approximate: str = 'none'):
        """build."""
        raise NotImplementedError
