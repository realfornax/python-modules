from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class ProcessingPipline(ABC):
    @abstractmethod
    def process(self, data: Any) -> Any:
        pass
