from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    def __init__(self, stream_id: str):
        self.stream_id = stream_id
        self.stream_type = None
        self.stream_name = None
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
        self.total_batches += 1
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
        self.total_batches += 1
        self.total_items += op
        return (
            f"Transaction analysis: {op} operations, net flow: {net:+} units"
        )


class EventStream(DataStream):
    def __init__(self, stream_id: str):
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
        self.total_batches += 1
        self.total_items += events
        return (
            f"Event analytics: {events} events, {error_no} error detected"
        )


class StreamProcessor:
    def __init__(self) -> None:
        self.processed_count = 0
        # self.processors = {
        #     'sensor': SensorStream(), ...}

    def process_stream(self, stream: DataStream,
                       data_batch: List[Any]) -> None:
        print(f"Stream ID: {stream.stream_id}, Type: {stream.stream_type}")
        batch_output = str(data_batch).replace("'", "")
        print(f"Processing {stream.stream_name} batch: {batch_output}")
        result = stream.process_batch(data_batch)
        print(result)
        self.processed_count += 1


def data_stream() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===")
    print()
    print("Initializing Sensor Stream...")
    stream = StreamProcessor()
    sensor = SensorStream("SENSOR_001")
    sensor_data = [
        "temp:22.5", "humidity:65", "pressure:1013"
    ]
    print(sensor.process_batch(sensor_data))
    stream.process_stream(sensor, sensor_data)
    print()
    print("Initializing Transaction Stream...")
    transaction = TransactionStream("TRANS_001")
    transaction_data = [
        "buy:100", "sell:150", "buy:75"
    ]
    stream.process_stream(transaction, transaction_data)
    print()
    print("Initializing Event Stream...")
    event = EventStream("EVENT_001")
    event_data = [
        "login", "error", "buy"
    ]
    stream.process_stream(event, event_data)


if __name__ == "__main__":
    data_stream()
