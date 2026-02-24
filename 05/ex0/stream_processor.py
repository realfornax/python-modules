from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self, processor_id: Optional[Dict[str, int]] = None) -> None:
        self.processor_id = processor_id
        self.verbose = True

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
        if data.__class__.__name__ == "int":
            if self.verbose:
                print("Validation: Numeric data verified")
            return True
        if data.__class__.__name__ == "list" and data:
            for item in data:
                if not item.__class__.__name__ == "int":
                    return False
            if self.verbose:
                print("Validation: Numeric data verified")
            return True
        return False

    def process(self, data: Any) -> str:
        try:
            if self.verbose:
                print(f"Processing data: {data}")
            if not self.validate(data):
                raise ValueError("Invalid numeric data")
            if data.__class__.__name__ == "int":
                result = (
                    f"Processed 1 numeric values, "
                    f"sum={data}, avg={data}"
                )
                return self.format_output(result)
            r_dict: Dict = {
                "val": len(data),
                "sum": sum(data),
                "avg": sum(data) / len(data)
            }
            result = (
                f"Processed {r_dict['val']} numeric values, "
                f"sum={r_dict['sum']}, avg={r_dict['avg']}"
            )
            return self.format_output(result)
        except Exception as e:
            return f"ERROR: {e}"


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if data.__class__.__name__ == "str":
            if self.verbose:
                print("Validation: Text data verified")
            return True
        return False

    def process(self, data: Any) -> str:
        try:
            if self.verbose:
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
        if data.__class__.__name__ == "str":
            if ":" in data:
                if self.verbose:
                    print("Validation: Log entry verified")
                return True
        return False

    def process(self, data: Any) -> str:
        try:
            if self.verbose:
                print(f"Processing data: \"{data}\"")
            if not self.validate(data):
                raise ValueError("Invalid log data")
            split = str(data).split(':')
            level = split[0].strip()
            message = split[1].strip()
            code = "ALERT" if level == "ERROR" else level
            result = f"[{code}]: {level} level detected: {message}"
            return self.format_output(result)
        except Exception as e:
            return f"ERROR: {e}"


def stream_processor() -> Union[bool, None]:
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    numeric_list = [1, 2, 3, 4, 5]
    numeric_proc = NumericProcessor()
    output = numeric_proc.process(numeric_list)
    print(output)
    print()
    print("Initializing Text Processor...")
    text = "Hello Nexus World"
    text_proc = TextProcessor()
    output = text_proc.process(text)
    print(output)
    print()
    print("Initializing Log Processor...")
    log = "ERROR: Connection timeout"
    log_proc = LogProcessor()
    output = log_proc.process(log)
    print(output)
    print()
    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    tasks: List = [
        (NumericProcessor(), [1, 2, 3]),
        (TextProcessor(), "Hello Nexus!"),
        (LogProcessor(), "INFO: System ready")
    ]
    counter = 1
    for processor, data in tasks:
        processor.verbose = False
        output = processor.process(data)
        clean = output.replace("Output: ", "")
        print(f"Result {counter}: {clean}")
        counter += 1
    print("\nFoundation systems online. Nexus ready for advanced streams.")
    return True


if __name__ == "__main__":
    stream_processor()
