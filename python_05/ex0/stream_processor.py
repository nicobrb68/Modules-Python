from abc import ABC, abstractmethod
from typing import Any, List, Tuple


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
        if not isinstance(data, list):
            return False
        return all(isinstance(x, int) for x in data)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Error: Invalid data format for NumericProcessor"
        count: int = len(data)
        total: int = sum(data)
        try:
            avg: float = total / count
        except ZeroDivisionError as e:
            print(e)
        res: str = f"Processed {count} numeric values, sum={total}, avg={avg}"
        return res


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Error: Invalid data format for TextProcessor"
        msg: str = "Processed text: "
        result: str = f"{msg}{len(data)} characters, {len(data.split())} words"
        return result


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            return "Error: Invalid data format for LogProcessor"
        result: str = ""
        if "ERROR" in data:
            result = "[ALERT] ERROR level detected: Connection timeout"
        elif "INFO" in data:
            result = "[INFO] INFO level detected: System ready"
        return result


def main() -> None:

    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    numdata: List[int] = [1, 2, 3, 4, 5]
    Num: NumericProcessor = NumericProcessor()
    print("Initializing Numeric Processor...")
    print(f"Processing data: {numdata}")
    if Num.validate(numdata):
        print("Validation: Numeric data verified")
    print(Num.format_output(Num.process(numdata)))

    textdata: str = "Hello Nexus World"
    Text: TextProcessor = TextProcessor()
    print("\nInitializing Text Processor...")
    print(f"Processing data: \"{textdata}\"")
    if Text.validate(textdata):
        print("Validation: Text data verified")
    print(Text.format_output(Text.process(textdata)))

    logdata: str = "ERROR: Connection timeout"
    Log: LogProcessor = LogProcessor()
    print("\nInitializing Log Processor...")
    print(f"Processing data: \"{logdata}\"")
    if Log.validate(logdata):
        print("Validation: Log entry verified")
    print(Log.format_output(Log.process(logdata)))

    print("\n=== Polymorphic Processing Demo ===\n")

    print("Processing multiple data types through same interface...")

    stream_data: List[Tuple[DataProcessor, Any]] = [
        (Num, [1, 2, 3]),
        (Text, "Data Matrix!"),
        (Log, "[INFO] Connection successfull")
    ]

    x: int
    obj: DataProcessor
    data: Any
    for x, (obj, data) in enumerate(stream_data, 1):
        result: str = obj.process(data)
        print(f"Result {x}: {result}")

    print("\nFoundation systems online. Nexus ready for advanced stream.")


if __name__ == "__main__":
    main()
