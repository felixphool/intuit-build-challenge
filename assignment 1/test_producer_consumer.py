import unittest
import threading
import queue
import time
from producer_consumer import ProducerConsumer

class TestProducerConsumer(unittest.TestCase):
    def test_thread_synchronization(self) -> None:
        pc = ProducerConsumer(buffer_size=5)
        pc.run()
        self.assertEqual(sorted(pc.destination_container), pc.source_container)
        self.assertEqual(len(pc.destination_container), len(pc.source_container))
    
    def test_concurrent_programming(self) -> None:
        pc = ProducerConsumer(buffer_size=3)
        producer_thread = threading.Thread(target=pc.producer)
        consumer_thread = threading.Thread(target=pc.consumer)
        producer_thread.start()
        consumer_thread.start()
        producer_thread.join()
        consumer_thread.join()
        self.assertTrue(producer_thread.ident is not None)
        self.assertTrue(consumer_thread.ident is not None)
        self.assertEqual(len(pc.destination_container), len(pc.source_container))
    
    def test_blocking_queue(self) -> None:
        pc = ProducerConsumer(buffer_size=2)
        pc.shared_queue.put(1)
        pc.shared_queue.put(2)
        self.assertTrue(pc.shared_queue.full())
        item = pc.shared_queue.get()
        self.assertEqual(item, 1)
        self.assertFalse(pc.shared_queue.full())
    
    def test_wait_notify_mechanism(self) -> None:
        pc = ProducerConsumer(buffer_size=5)
        self.assertFalse(pc.producer_finished.is_set())
        pc.producer_finished.set()
        self.assertTrue(pc.producer_finished.is_set())
        pc.producer_finished.clear()
        self.assertFalse(pc.producer_finished.is_set())
    
    def test_queue_operations(self) -> None:
        pc = ProducerConsumer(buffer_size=10)
        test_items = [1, 2, 3, 4, 5]
        for item in test_items:
            pc.shared_queue.put(item)
        self.assertEqual(pc.shared_queue.qsize(), len(test_items))
        retrieved_items = []
        while not pc.shared_queue.empty():
            retrieved_items.append(pc.shared_queue.get())
        self.assertEqual(retrieved_items, test_items)
    
    def test_lock_mechanism(self) -> None:
        pc = ProducerConsumer(buffer_size=5)
        def add_to_destination(value: int) -> None:
            with pc.lock:
                pc.destination_container.append(value)
        threads = []
        for i in range(10):
            thread = threading.Thread(target=add_to_destination, args=(i,))
            threads.append(thread)
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(len(pc.destination_container), 10)
        self.assertEqual(sorted(pc.destination_container), list(range(10)))
    
    def test_data_integrity(self) -> None:
        pc = ProducerConsumer(buffer_size=5)
        pc.run()
        self.assertEqual(set(pc.destination_container), set(pc.source_container))
        self.assertEqual(len(pc.destination_container), len(pc.source_container))
    
    def test_empty_queue_timeout(self) -> None:
        pc = ProducerConsumer(buffer_size=5)
        start_time = time.time()
        try:
            pc.shared_queue.get(timeout=0.5)
        except queue.Empty:
            elapsed_time = time.time() - start_time
            self.assertGreaterEqual(elapsed_time, 0.5)

if __name__ == "__main__":
    unittest.main()

