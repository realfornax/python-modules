from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    def __init__(self, stream_id: str):
        self.stream_id = stream_id
        self.stream_type = "Unknown"
        self.total_batches = 0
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
            "total_batches": self.total_batches,
            "total_items": self.total_items
        }


class SensorStream(DataStream):
    def __init__(self, stream_id: str):
        super().__init__(stream_id)
        self.stream_type = "Environmental Data"

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 readings processed"
        data = [
            float(item.split(":")[1])
            for item in data_batch
            if isinstance(item, str)
        ]
        items = len(data)
        self.total_batches += 1
        self.total_items += items
        avg = sum(data) / items
        return (
            f"Sensor analysis: {self.stream_id}: {items} "
            f"readings proccessed, avg temp: {avg:.1f}°C"
        )


class TransactionStream(DataStream):
    pass


class EventStream(DataStream):
    pass


class StreamProcessor:
    def __init__(self) -> None:
        self.processed_count = 0

    def process_stream(self, stream: DataStream,
                       data_batch: List[Any]) -> None:
        print(f"Stream ID: {stream.stream_id}, Type: {stream.stream_type}")
        print(f"Processing batch: {data_batch}")
        result = stream.process_batch(data_batch)
        print(result)
        self.processed_count += 1


def data_stream() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    print("Initializing Sensor Stream...")
    stream = StreamProcessor()
    sensor = SensorStream("SENSOR_001")
    data = [
        "temp:22.5", "humidity:65", "pressure:1013"
    ]
    stream.process_stream(sensor, data)


if __name__ == "__main__":
    data_stream()
