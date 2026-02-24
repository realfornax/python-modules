from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    def __init__(self, stream_id: str) -> None:
        self.stream_id = stream_id
        self.stream_type = ""
        self.stream_name = ""
        self.total_batches = 0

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
            "total_batches": self.total_batches
        }


class SensorStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "Environmental Data"
        self.stream_name = "sensor"
        self.critical_alerts = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 readings processed"
        valid_data = self.filter_data(data_batch)
        self.total_batches += len(valid_data)
        data = []
        try:
            parse = [
                item.split(":")
                for item in valid_data
                if isinstance(item, str) and ":" in item
                ]
            data = [
                float(val)
                for key, val in parse
                if key == "temp"
                ]
            value = [
                float(val)
                for _, val in parse
                ]
            critical = [
                v for v in value if v > 50
            ]
            self.critical_alerts += len(critical)
        except Exception as e:
            print(f"ERROR processing sensor data: {e}")
        avg = sum(data) / len(data) if data else 0.0
        return (
            f"Sensor analysis: {len(valid_data)} "
            f"readings proccessed, avg temp: {avg:.1f}°C"
        )

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats = super().get_stats()
        stats["critical_alerts"] = self.critical_alerts
        return stats


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "Financial Data"
        self.stream_name = "transaction"
        self.large_transactions = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 operations"
        valid_data = self.filter_data(data_batch)
        self.total_batches += len(valid_data)
        net = 0
        try:
            parsed = [
                item.split(":")
                for item in valid_data
                if isinstance(item, str) and ":" in item]
            net = sum([
                int(value)
                if action != "sell"
                else -int(value)
                for action, value in parsed])
            large = [
                int(value)
                for _, value in parsed
                if int(value) > 100]
            self.large_transactions += len(large)
        except Exception as e:
            print(f"ERROR processing transaction data: {e}")
        return (
            f"Transaction analysis: {len(valid_data)} operations, "
            f"net flow: {net:+} units"
        )

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats = super().get_stats()
        stats["large_transactions"] = self.large_transactions
        return stats


class EventStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.stream_type = "System Events"
        self.stream_name = "event"
        self.error_events = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not data_batch:
            return f"{self.stream_id}: 0 events, 0 error detected"
        valid_data = self.filter_data(data_batch)
        self.total_batches += len(valid_data)
        try:
            errors = [
                item for item in valid_data
                if str(item) == "error"]
            self.error_events += len(errors)
        except Exception as e:
            print(f"ERROR processing event data: {e}")
        return (
            f"Event analysis: {len(valid_data)} events, "
            f"{self.error_events} error detected"
        )

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats = super().get_stats()
        stats["error_events"] = self.error_events
        return stats


class StreamProcessor:
    def __init__(self) -> None:
        self.processors = {
            'sensor': SensorStream("SENSOR_001"),
            'transaction': TransactionStream("TRANS_001"),
            'event': EventStream("EVENT_001")
        }

    def process_stream(self, data_batch: List[Any],
                       display: bool = True) -> None:
        mix: Dict[str, List[Any]] = {
            "sensor": [], "transaction": [], "event": []}
        for item in data_batch:
            if isinstance(item, str):
                if "temp:" in item or "humidity:" in item or \
                   "pressure:" in item:
                    mix['sensor'].append(item)
                elif "buy:" in item or "sell:" in item:
                    mix['transaction'].append(item)
                else:
                    mix['event'].append(item)
            else:
                mix['event'].append(item)
        for key, batch in mix.items():
            if not batch:
                continue
            stream = self.processors[key]
            if display:
                print(f"Stream ID: {stream.stream_id},"
                      f"Type: {stream.stream_type}")
                output = str(batch).replace("'", "")
                print(f"Processing {stream.stream_name} batch: {output}")
                result = stream.process_batch(batch)
                print(result)
            else:
                stream.process_batch(batch)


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
    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...")
    mixed_stream = StreamProcessor()
    mixed_batch = [
        "temp:55.5", "temp:60.0",
        "buy:150", "sell:50", "buy:20", "sell:10",
        "error", "login", "logout"
    ]
    mixed_stream.process_stream(mixed_batch, display=False)
    s_stats = mixed_stream.processors['sensor'].get_stats()
    t_stats = mixed_stream.processors['transaction'].get_stats()
    e_stats = mixed_stream.processors['event'].get_stats()
    print()
    print("Batch 1 Results:")
    print(f"- Sensor data: {s_stats['total_batches']} reading processed")
    print(f"- Transcation data: "
          f"{t_stats['total_batches']} operation processed")
    print(f"- Event data: {e_stats['total_batches']} events processed")
    print()
    print("Stream filtering active: High-priority data only")
    critical = s_stats['critical_alerts']
    large = t_stats['large_transactions']
    print(f"Filtered results: {critical} critical sensor alerts, "
          f"{large} large transaction")
    print()
    print("All streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    data_stream()
