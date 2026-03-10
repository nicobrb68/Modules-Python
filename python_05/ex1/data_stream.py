from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):

    def __init__(self, stream_id: str) -> None:
        self.stream_id: str = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {
            "id": self.stream_id,
            "type": "Generic Stream"
        }


class SensorStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.value_count: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        self.value_count = 0

        valid_lst: List[Union[int, float]] = [
            x for x in data_batch if isinstance(x, (int, float))
        ]
        self.value_count = len(valid_lst)
        labels: List[str] = ["temp", "humidity", "pressure"]
        parts: List[str] = []

        for label, value in zip(labels, valid_lst):
            parts.append(f"{label}: {value}")
        batch_display: str = ", ".join(parts)

        avg: Optional[float] = valid_lst[0] if valid_lst else None

        line1: str = f"Processing sensor batch: [{batch_display}]"
        avg_str: str = f"{avg:.1f}" if avg is not None else "N/A"
        line2: str = (
            f"Sensor analysis: {len(valid_lst)} readings processed, "
            f"avg temp: {avg_str}°C"
        )
        return f"{line1}\n{line2}"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = "Environmental Data"
        stats["readings"] = self.value_count
        return stats

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "high":
            filtered_high: List[Any] = [
                x for x in data_batch
                if isinstance(x, (int, float)) and x > 30
            ]
            return filtered_high
        elif criteria == "low":
            filtered_low: List[Any] = [
                x for x in data_batch
                if isinstance(x, (int, float)) and x < 10
            ]
            return filtered_low
        else:
            return data_batch


class TransactionStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.flow: float = 0
        self.total: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        self.flow = 0
        self.total = 0

        valid_list: List[Union[int, float]] = [
            x for x in data_batch if isinstance(x, (int, float))
        ]
        self.flow = sum(valid_list)
        self.total = len(valid_list)
        return (
            f"Transaction analysis: {len(valid_list)} operations, "
            f"net flow: {self.flow:+} units"
        )

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = "Financial Data"
        stats["operations"] = self.total
        return stats

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "high":
            return [
                x for x in data_batch
                if isinstance(x, (int, float)) and abs(x) > 100
            ]
        return super().filter_data(data_batch, criteria)


class EventStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.error_count: int = 0
        self.total_event: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        self.error_count = 0
        self.total_event = 0

        valid_events: List[Any] = [x for x in data_batch if isinstance(x, str)]

        for x in valid_events:
            if x == "error":
                self.error_count += 1

        self.total_event = len(valid_events)
        return (
            f"Event analysis: {self.total_event} events, "
            f"{self.error_count} error detected"
        )

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = "System Events"
        stats["errors"] = self.error_count
        stats["events"] = self.total_event
        return stats

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria == "critical":
            return [x for x in data_batch if x == "error"]
        return super().filter_data(data_batch, criteria)


class StreamProcessor():

    def __init__(self) -> None:
        self.stream: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        self.stream.append(stream)

    def process_all(self, data_batch: List[Any]) -> None:
        stream: DataStream
        for stream in self.stream:
            try:
                stream.process_batch(data_batch)
                stats: Dict[str, Union[str, int, float]] = stream.get_stats()

                if stats["type"] == "Environmental Data":
                    print(f"- Sensor data: {stats.get('readings', 0)} "
                          "readings processed")
                elif stats["type"] == "Financial Data":
                    print(f"- Transaction data: {stats.get('operations', 0)} "
                          "operations processed")
                elif stats["type"] == "System Events":
                    print(f"- Event data: {stats.get('events', 0)} "
                          "events processed")
            except Exception as e:
                print(f"Error: {e}")


def main() -> None:

    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    sensor: SensorStream = SensorStream("SENSOR_001")
    transaction: TransactionStream = TransactionStream("TRANS_001")
    event: EventStream = EventStream("EVENT_001")
    processor: StreamProcessor = StreamProcessor()

    print("Initializing Sensor Stream...")
    stats_sensor: Dict[str, Union[str, int, float]] = sensor.get_stats()
    print(f"Stream ID: {stats_sensor['id']}, Type: {stats_sensor['type']}")
    batch_sensor: List[Union[int, float]] = [22.5, 65, 1013]
    print(sensor.process_batch(batch_sensor))

    print("\nInitializing Transaction Stream...")
    stats_trans: Dict[str, Union[str, int, float]] = transaction.get_stats()
    print(f"Transaction ID: {stats_trans['id']}, Type: {stats_trans['type']}")
    print("Processing transaction batch: [buy:100, sell:150, buy:75]")
    trans_batch: List[int] = [100, -150, 75]
    print(transaction.process_batch([100, -150, 75]))

    print("\nInitializing Event Stream...")
    event_stats: Dict[str, Union[str, int, float]] = event.get_stats()
    print(f"Stream ID: {event_stats['id']}, Types: {event_stats['type']}")
    event_batch: List[str] = ["login", "error", "logout"]
    print(f"Processing event batch: {event_batch}")
    print(event.process_batch(event_batch))

    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")
    processor.add_stream(sensor)
    processor.add_stream(transaction)
    processor.add_stream(event)
    all_batch: List[Any] = batch_sensor + trans_batch + event_batch

    print("Batch 1 Results:")
    processor.process_all(all_batch)

    print("\nStream filtering active: High-prioriy data only")
    sensors_high: List[Any] = sensor.filter_data(all_batch, "high")
    trans_high: List[Any] = transaction.filter_data(all_batch, "high")

    print(f"Filtered results: {len(sensors_high)} critical sensor alerts, "
          f"{len(trans_high)} large transactions\n")
    print("All streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    main()
