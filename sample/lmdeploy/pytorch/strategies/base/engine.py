# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
# Copyright (c) OpenMMLab. All rights reserved.
from abc import ABC, abstractmethod


class EngineStrategy(ABC):
    """Engine strategy."""

    @abstractmethod
    def get_prealloc_size(self, is_decoding: bool) -> int:
        """Get prealloc_size."""
        pass

    @abstractmethod
    def get_num_loops(self, is_decoding: bool) -> int:
        """Get num_loops."""
        pass
