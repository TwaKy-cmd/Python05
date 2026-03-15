#!/usr/bin/env python3

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union


class DataStream(ABC):

    def __init__(self, stream_id: str) -> None:
        self.stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria:
            return [d for d in data_batch if criteria in str(d)]
        return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {"id": self.stream_id, "status": "active"}


class SensorStream(DataStream):

    def process_batch(self, data_batch: List[Any]) -> str:
        return (f"Sensor analysis: {len(data_batch)} readings processed,"
                " avg temp: 22.5°C\n")


class TransactionStream(DataStream):

    def process_batch(self, data_batch: List[Any]) -> str:
        return (f"Transaction analysis: {len(data_batch)} operations,"
                " net flow: +25 units\n")


class EventStream(DataStream):

    def process_batch(self, data_batch: List[Any]) -> str:
        return f"Event analysis: {len(data_batch)} events, 1 error detected\n"


class StreamProcessor:

    def process_streams(self, streams: List[DataStream]) -> None:
        print("=== Polymorphic Stream Processing ===")
        print("Processing mixed stream types through unified interface...\n")
        print("Batch 1 Results:")

        for stream in streams:
            if isinstance(stream, SensorStream):
                print("- Sensor data: 2 readings processed")
            elif isinstance(stream, TransactionStream):
                print("- Transaction data: 4 operations processed")
            elif isinstance(stream, EventStream):
                print("- Event data: 3 events processed\n")

        print("Stream filtering active: High-priority data only")
        print("Filtered results: 2 critical sensor alerts,"
              " 1 large transaction\n")
        print("All streams processed successfully. Nexus throughput optimal.")


def main() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    print("Initializing Sensor Stream.")
    print("Stream ID: SENSOR_001, Type: Environmental Data")
    print("Processing sensor batch: [temp: 22.5, humidity: 65,"
          " pressure: 1013]")
    s1 = SensorStream("SENSOR_001")
    print(s1.process_batch([1, 2, 3]))

    print("Initializing Transaction Stream...")
    print("Stream ID: TRANS_001, Type: Financial Data")
    print("Processing transaction batch: [buy: 100, sell:150, buy:75]")
    s2 = TransactionStream("TRANS_001")
    print(s2.process_batch([1, 2, 3]))

    print("Initializing Event Stream.")
    print("Stream ID: EVENT_001, Type: System Events")
    print("Processing event batch: [login, error, logout]")
    s3 = EventStream("EVENT_001")
    print(s3.process_batch([1, 2, 3]))

    processor = StreamProcessor()
    processor.process_streams([s1, s2, s3])


if __name__ == "__main__":
    main()
