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
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if data.__class__.__name__ == "list" and data:
            for item in data:
                if not item.__class__.__name__ == "int":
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
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if data.__class__.__name__:
            print("Validation: Text data verified")
            return True
        return False

    def process(self, data: Any) -> str:
        try:
            print(f"Processing data: \"{data}\"")
            if not self.validate(data):
                raise ValueError("Invalid text data")
            text_l = len(data)
            text_w = len(str(data).split())
            result = f"Processed text: {text_l} characters, {text_w} words"
            return self.format_output(result)
        except Exception as e:
            return f"ERROR: {e}"


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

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
    print()
    print("Initializing Text Processor...")
    text = "Hello Nexus World1"
    text_proc = TextProcessor()
    output = text_proc.process(text)
    print(output)


if __name__ == "__main__":
    stream_processor()
