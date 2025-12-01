import threading
import queue
import time
import random
from typing import List

class ProducerConsumer:
    def __init__(self, buffer_size: int = 10):
        self.shared_queue: queue.Queue = queue.Queue(maxsize=buffer_size)
        self.source_container: List[int] = list(range(1, 21))
        self.destination_container: List[int] = []
        self.lock: threading.Lock = threading.Lock()
        self.producer_finished: threading.Event = threading.Event()
    
    def producer(self) -> None:
        for item in self.source_container:
            self.shared_queue.put(item)
            print(f"Producer: Produced item {item}. Queue size: {self.shared_queue.qsize()}")
            time.sleep(random.uniform(0.1, 0.3))
        self.producer_finished.set()
        print("Producer: Finished producing all items.")
    
    def consumer(self) -> None:
        while not self.producer_finished.is_set() or not self.shared_queue.empty():
            try:
                item = self.shared_queue.get(timeout=0.5)
                with self.lock:
                    self.destination_container.append(item)
                print(f"Consumer: Consumed item {item}. Destination size: {len(self.destination_container)}")
                time.sleep(random.uniform(0.1, 0.3))
                self.shared_queue.task_done()
            except queue.Empty:
                continue
        print("Consumer: Finished consuming all items.")
    
    def run(self) -> None:
        producer_thread = threading.Thread(target=self.producer, name="ProducerThread")
        consumer_thread = threading.Thread(target=self.consumer, name="ConsumerThread")
        producer_thread.start()
        consumer_thread.start()
        producer_thread.join()
        consumer_thread.join()
        print(f"\nFinal Results:")
        print(f"Source Container: {self.source_container}")
        print(f"Destination Container: {self.destination_container}")
        print(f"All items transferred successfully: {sorted(self.destination_container) == self.source_container}")

def main() -> None:
    print("Starting Producer-Consumer Pattern Demonstration\n")
    pc = ProducerConsumer(buffer_size=5)
    pc.run()

if __name__ == "__main__":
    main()

