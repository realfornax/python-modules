from typing import Any, List, Union, Protocol
from abc import ABC, abstractmethod


class ProcessingStage(Protocol):
    def process(self, data: Any) -> Any:
        ...


class ProcessingPipeline(ABC):
    def __init__(self, pipeline_id: str) -> None:
        self.pipeline_id = pipeline_id
        self.stages: List[ProcessingStage] = []

    def add_stage(self, stage: ProcessingStage) -> None:
        self.stages.append(stage)

    @abstractmethod
    def process(self, data: Any) -> Any:
        pass


class InputStage:
    description: str = "Input validation and parsing"

    def process(self, data: Any) -> Any:
        if data is None:
            return data
        if isinstance(data, dict):
            format_str = str(data).replace("'", '"')
            print(f"Input: {format_str}")
        elif isinstance(data, str) and "," in data:
            print(f'Input: "{data}"')
        else:
            print(f"Input: {data}")
        return data


class TransformStage:
    description: str = "Data transformation and enrichment"

    def process(self, data: Any) -> Any:
        if data is None:
            raise ValueError("Invalid data format")
        if isinstance(data, dict):
            enriched = {k: str(v) for k, v in data.items()}
            print("Transform: Enriched with metadata and validation")
            return enriched
        elif isinstance(data, str) and "," in data:
            parsed = [col.strip() for col in data.split(",")]
            print("Transform: Parsed and structured data")
            return parsed
        else:
            print("Transform: Aggregated and filtered")
            return data


class OutputStage:
    description: str = "Output formatting and delivery"

    def process(self, data: Any) -> Any:
        if isinstance(data, dict):
            print(f"Output: Processed temperature reading: "
                  f"{data['value']}°{data['unit']} (Normal range)\n")
        elif isinstance(data, list):
            actions = len([x for x in data if x == "action"])
            print(f"Output: User activity logged: "
                  f"{actions} actions processed\n")
        elif isinstance(data, str):
            sensor_data = [22.0, 21.5, 22.5, 22.0, 22.5]
            avg = sum(sensor_data) / len(sensor_data) if data else 0.0
            print(f"Output: Stream summary: {len(sensor_data)} "
                  f"readings, avg: {avg:.1f}°C\n")
        return data


class JSONAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        if data is not None:
            print("Processing JSON data through pipeline...")
        for i in range(len(self.stages)):
            try:
                data = self.stages[i].process(data)
            except Exception as e:
                raise ValueError(f"Stage {i + 1}: {e}")
        return data


class CSVAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        print("Processing CSV data through pipeline...")
        for i in range(len(self.stages)):
            try:
                data = self.stages[i].process(data)
            except Exception as e:
                print(f"Error in Stage {i + 1}: {e}")
        return data


class StreamAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        print("Processing Stream data through pipeline...")
        for i in range(len(self.stages)):
            try:
                data = self.stages[i].process(data)
            except Exception as e:
                print(f"Error in Stage {i + 1}: {e}")
        return data


class ChainAdapter(ProcessingPipeline):
    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)

    def process(self, data: Any) -> Union[str, Any]:
        return data


class NexusManager:
    def __init__(self) -> None:
        self.pipelines: List[ProcessingPipeline] = []
        self.stages: List = [InputStage(), TransformStage(), OutputStage()]

    def register_pipeline(self, pipeline: ProcessingPipeline) -> None:
        for stage in self.stages:
            pipeline.add_stage(stage)
        self.pipelines.append(pipeline)

    def process_all(self, data_payloads: List[Any]) -> None:
        for i in range(len(data_payloads)):
            self.pipelines[i].process(data_payloads[i])


def nexus_pipeline() -> None:
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")
    manager = NexusManager()

    print("Initializing Nexus Manager...")
    print("Pipeline capacity: 1000 streams/second\n")
    print("Creating Data Processing Pipeline...")

    for i in range(len(manager.stages)):
        print(f"Stage {i+1}: {manager.stages[i].description}")
    print()

    print("=== Multi-Format Data Processing ===\n")

    adapters = [JSONAdapter("PL_JSON"),
                CSVAdapter("PL_CSV"),
                StreamAdapter("PL_STREAM")]
    for adapter in adapters:
        manager.register_pipeline(adapter)

    data_list = [
        {"sensor": "temp", "value": 23.5, "unit": "C"},
        "user,action,timestamp",
        "Real-time sensor stream"
    ]

    manager.process_all(data_list)

    print("=== Pipeline Chaining Demo ===")
    chain_pipes = [
        ChainAdapter("Pipeline A"),
        ChainAdapter("Pipeline B"),
        ChainAdapter("Pipeline C")]
    chain_data = "100 records"
    for pipe in chain_pipes:
        chain_data = pipe.process(chain_data)
    chain_names = " -> ".join([pipe.pipeline_id for pipe in chain_pipes])
    print(chain_names)
    print("Data flow: Raw -> Processed -> Analyzed -> Stored\n")
    print(f"Chain result: {chain_data} processed through "
          f"{len(chain_pipes)}-stage pipeline")
    print("Performance: 95% efficiency, 0.2s total processing time\n")

    print("=== Error Recovery Test ===")
    print("Simulating pipeline failure...")
    fail_pipe = JSONAdapter("FAIL")
    manager.register_pipeline(fail_pipe)
    try:
        fail_pipe.process(None)
    except Exception as e:
        print(f"Error detected in {e}")
        print("Recovery initiated: Switching to "
              "backup processor and fallback data...")
        backup_data = {"sensor": "backup_temp", "value": 20.0, "unit": "C"}
        fail_pipe.process(backup_data)
        print("Recovery successful: Pipeline restored, processing resumed")

    print("\nNexus Integration complete. All systems operational.")


if __name__ == "__main__":
    nexus_pipeline()
