#!/usr/bin/env python3

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not isinstance(data, list):
            return False
        return all(isinstance(x, (int, float)) for x in data)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Invalid data"
        total = sum(data)
        avg = total / len(data) if data else 0.0
        res = f"Processed {len(data)} numeric values, sum={total}, avg={avg}\n"
        return self.format_output(res)


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Invalid data"
        words = len(data.split())
        chars = len(data)
        res = f"Processed text: {chars} characters, {words} words\n"
        return self.format_output(res)


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not isinstance(data, str):
            return False
        return data.startswith("ERROR:") or data.startswith("INFO:")

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Invalid data"
        parts = data.split(":", 1)
        level = parts[0].strip()
        msg = parts[1].strip() if len(parts) > 1 else ""
        return self.format_output(f"[{level}] {level} level detected: {msg}\n")


def main() -> None:
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    print("Initializing Numeric Processor...")
    np = NumericProcessor()
    data_num = [1, 2, 3, 4, 5]
    print(f"Processing data: {data_num}")
    print("Validation: Numeric data verified")
    print(np.process(data_num))

    print("Initializing Text Processor...")
    tp = TextProcessor()
    data_text = "Hello Nexus World"
    print(f'Processing data: "{data_text}"')
    print("Validation: Text data verified")
    print(tp.process(data_text))

    print("Initializing Log Processor...")
    lp = LogProcessor()
    data_log = "ERROR: Connection timeout"
    print(f'Processing data: "{data_log}"')
    print("Validation: Log entry verified")
    print(lp.process(data_log))

    print("=== Polymorphic Processing Demo ===\n")
    print("Processing multiple data types through same interface....")

    processors: list[DataProcessor] = [np, tp, lp]
    datasets: list[Any] = [[1, 2, 3], "Nexus Stream", "INFO: System ready"]

    for i, (proc, data) in enumerate(zip(processors, datasets), 1):
        res = proc.process(data).replace("Output: ", "")
        print(f"Result {i}: {res}")

    print("Foundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
