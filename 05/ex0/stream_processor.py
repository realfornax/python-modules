from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list) and data:
            for item in data:
                if not isinstance(item, (int, float)):
                    return False
            print("Validation: Numeric data verified")
            return True
        return False

    def process(self, data: Any) -> str:
        try:
            print("Processing data:", data)
            if not self.validate(data):
                raise ValueError("Invalid numeric data")
            num_t = len(data)
            num_s = sum(data)
            num_a = num_s / num_t
            result = (
                f"Processed {num_t} numeric values, "
                f"sum={num_s}, avg={num_a}"
            )
            return self.format_output(result)
        except Exception as e:
            return f"ERROR: {e}"


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return super().validate(data)

    def process(self, data: Any) -> str:
        return super().process(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return super().validate(data)

    def process(self, data: Any) -> str:
        return super().process(data)


def stream_processor() -> None:
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    numeric_list = [1, 2, 3, 4, 5]
    numeric_proc = NumericProcessor()
    output = numeric_proc.process(numeric_list)
    print(output)


if __name__ == "__main__":
    stream_processor()
