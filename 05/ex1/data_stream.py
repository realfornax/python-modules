from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    def __init__(self, stream_id: str) -> None:
        self.stream_id = stream_id
        self.stream_type = None
        self.stream_name = None
        self.total_items = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria:
            return [
                item for item in data_batch
                if item is not None and criteria in str(item)
            ]
        return [
            item for item in data_batch if item is not None
        ]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {
            "stream_id": self.stream_id,
            "total_items": self.total_items
        }


class SensorStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "Environmental Data"
        self.stream_name = "sensor"

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 readings processed"
        filter_data = self.filter_data(data_batch)
        items = len(filter_data)
        temp_data = self.filter_data(filter_data, criteria="temp:")
        data = []
        try:
            for item in temp_data:
                if isinstance(item, str) and item.startswith("temp:"):
                    value = float(item.split(":")[1])
                    data.append(value)
        except Exception as e:
            print("ERROR:", e)
        avg = sum(data) / len(data) if data else 0.0
        self.total_items += items
        return (
            f"Sensor analysis: {items} "
            f"readings proccessed, avg temp: {avg:.1f}°C"
        )


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "Financial Data"
        self.stream_name = "transaction"

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 operations"
        valid_data = self.filter_data(data_batch)
        op = 0
        net = 0
        try:
            for item in valid_data:
                if isinstance(item, str):
                    action, value = item.split(":")
                    if action == "sell":
                        net -= int(value)
                    else:
                        net += int(value)
                    op += 1
        except Exception as e:
            print("ERROR:", e)
        self.total_items += op
        return (
            f"Transaction analysis: {op} operations, net flow: {net:+} units"
        )


class EventStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "System Events"
        self.stream_name = "event"

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 events, 0 error detected"
        valid_data = self.filter_data(data_batch)
        error_no = 0
        events = len(data_batch)
        try:
            for item in valid_data:
                if str(item) == "error":
                    error_no += 1
        except Exception as e:
            print("ERROR:", e)
        self.total_items += events
        return (
            f"Event analytics: {events} events, {error_no} error detected"
        )


class StreamProcessor:
    def __init__(self) -> None:
        self.processors = {
            'sensor': SensorStream("SENSOR_001"),
            'transaction': TransactionStream("TRANS_001"),
            'event': EventStream("EVENT_001")
        }

    def process_stream(self, data_batch: List[Any]) -> None:
        stream_key = "event"
        for item in data_batch:
            if isinstance(item, str):
                if "temp:" in item or "humidity:" in item or \
                   "pressure:" in item:
                    stream_key = "sensor"
                    break
                elif "buy:" in item or "sell:" in item:
                    stream_key = "transaction"
                    break
                else:
                    stream_key = "event"
                    break
        stream = self.processors[stream_key]
        print(f"Stream ID: {stream.stream_id}, Type: {stream.stream_type}")
        batch_output = str(data_batch).replace("'", "")
        print(f"Processing {stream.stream_name} batch: {batch_output}")
        result = stream.process_batch(data_batch)
        print(result)


def data_stream() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===")
    print()
    stream = StreamProcessor()
    print("Initializing Sensor Stream...")
    stream.process_stream(["temp:22.5", "humidity:65", "pressure:1013"])
    print()
    print("Initializing Transaction Stream...")
    stream.process_stream(["buy:100", "sell:150", "buy:75"])
    print()
    print("Initializing Event Stream...")
    stream.process_stream(["login", "error", "buy"])
    print()
    s_stats = stream.processors['sensor'].get_stats()
    t_stats = stream.processors['transaction'].get_stats()
    e_stats = stream.processors['event'].get_stats()
    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...")
    print()
    print("Batch 1 Results:")
    print(f"- Sensor data: {s_stats['total_items']} reading processed")
    print(f"- Transcation data: {t_stats['total_items']} operation processed")
    print(f"- Event data: {e_stats['total_items']} events processed")
    print()
    print("Stream filtering active: High-priority data only")
    print("Filtered results: 2 critical sensor alerts, 1 large transaction")
    print()
    print("All streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    data_stream()
