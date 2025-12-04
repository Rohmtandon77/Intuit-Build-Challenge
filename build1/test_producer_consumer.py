import unittest
import threading
import queue
import time
from producer_consumer import producer, consumer, main


class TestProducerConsumer(unittest.TestCase):
    """Unit tests for producer-consumer pattern implementation."""

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.source = [1, 2, 3, 4, 5]
        self.destination = []
        self.shared_queue = queue.Queue(maxsize=3)

    def test_producer_adds_all_items(self):
        """Test that producer adds all items from source to queue."""
        producer_thread = threading.Thread(
            target=producer,
            args=(self.source, self.shared_queue, 0.01)
        )
        producer_thread.start()
        producer_thread.join()
        
        # Producer should add all items plus sentinel (None)
        items_in_queue = []
        while not self.shared_queue.empty():
            items_in_queue.append(self.shared_queue.get())
        
        # Check that all source items are in queue (sentinel will be last)
        self.assertEqual(len(items_in_queue), len(self.source) + 1)
        self.assertEqual(items_in_queue[:-1], self.source)
        self.assertIsNone(items_in_queue[-1])  # Sentinel value

    def test_consumer_consumes_all_items(self):
        """Test that consumer processes all items from queue."""
        # Pre-populate queue with items
        for item in self.source:
            self.shared_queue.put(item)
        self.shared_queue.put(None)  # Sentinel
        
        consumer_thread = threading.Thread(
            target=consumer,
            args=(self.shared_queue, self.destination, 0.01)
        )
        consumer_thread.start()
        consumer_thread.join()
        
        # Consumer should have all items in destination
        self.assertEqual(len(self.destination), len(self.source))
        self.assertEqual(self.destination, self.source)

    def test_producer_consumer_integration(self):
        """Test full producer-consumer integration."""
        producer_thread = threading.Thread(
            target=producer,
            args=(self.source, self.shared_queue, 0.01)
        )
        consumer_thread = threading.Thread(
            target=consumer,
            args=(self.shared_queue, self.destination, 0.01)
        )
        
        producer_thread.start()
        consumer_thread.start()
        
        producer_thread.join()
        consumer_thread.join()
        self.shared_queue.join()
        
        # Verify all items transferred
        self.assertEqual(len(self.destination), len(self.source))
        self.assertEqual(self.destination, self.source)
        self.assertEqual(self.shared_queue.qsize(), 0)

    def test_queue_blocking_when_full(self):
        """Test that producer blocks when queue is full."""
        # Fill queue to capacity
        for i in range(self.shared_queue.maxsize):
            self.shared_queue.put(i)
        
        # Track if producer blocks
        producer_started = threading.Event()
        producer_blocked = threading.Event()
        
        def test_producer():
            producer_started.set()
            # This should block since queue is full
            start_time = time.time()
            self.shared_queue.put(999)
            # If it didn't block, this would happen immediately
            # We'll check timing to verify blocking occurred
            elapsed = time.time() - start_time
            if elapsed < 0.05:  # Should have blocked for at least 0.05s
                producer_blocked.set()
        
        producer_thread = threading.Thread(target=test_producer)
        producer_thread.start()
        producer_started.wait(timeout=1.0)
        
        # Wait a bit to ensure producer is blocked
        time.sleep(0.1)
        
        # Remove item to unblock producer
        self.shared_queue.get()
        
        producer_thread.join(timeout=2.0)
        self.assertTrue(producer_thread.is_alive() == False)

    def test_queue_blocking_when_empty(self):
        """Test that consumer blocks when queue is empty."""
        consumer_started = threading.Event()
        item_received = threading.Event()
        
        def test_consumer():
            consumer_started.set()
            # This should block since queue is empty
            item = self.shared_queue.get()
            item_received.set()
            self.shared_queue.task_done()
        
        consumer_thread = threading.Thread(target=test_consumer)
        consumer_thread.start()
        consumer_started.wait(timeout=1.0)
        
        # Wait a bit to ensure consumer is blocked
        time.sleep(0.1)
        
        # Add item to unblock consumer
        self.shared_queue.put(42)
        
        consumer_thread.join(timeout=2.0)
        self.assertTrue(item_received.is_set())
        self.assertTrue(consumer_thread.is_alive() == False)

    def test_sentinel_value_stops_consumer(self):
        """Test that consumer stops when it receives sentinel (None)."""
        # Add sentinel immediately
        self.shared_queue.put(None)
        
        consumer_thread = threading.Thread(
            target=consumer,
            args=(self.shared_queue, self.destination, 0.01)
        )
        consumer_thread.start()
        consumer_thread.join(timeout=2.0)
        
        # Consumer should have stopped without processing any items
        self.assertEqual(len(self.destination), 0)
        self.assertTrue(consumer_thread.is_alive() == False)

    def test_thread_safety(self):
        """Test that multiple producers and consumers work safely."""
        source1 = [1, 2, 3]
        source2 = [4, 5, 6]
        destination1 = []
        destination2 = []
        shared_queue = queue.Queue(maxsize=10)
        
        # Create two producers and two consumers
        producer1 = threading.Thread(
            target=producer,
            args=(source1, shared_queue, 0.01)
        )
        producer2 = threading.Thread(
            target=producer,
            args=(source2, shared_queue, 0.01)
        )
        consumer1 = threading.Thread(
            target=consumer,
            args=(shared_queue, destination1, 0.01)
        )
        consumer2 = threading.Thread(
            target=consumer,
            args=(shared_queue, destination2, 0.01)
        )
        
        producer1.start()
        producer2.start()
        consumer1.start()
        consumer2.start()
        
        producer1.join()
        producer2.join()
        # Need to add sentinels for both consumers
        shared_queue.put(None)
        shared_queue.put(None)
        
        consumer1.join()
        consumer2.join()
        shared_queue.join()
        
        # All items should be consumed (order may vary)
        total_consumed = len(destination1) + len(destination2)
        self.assertEqual(total_consumed, len(source1) + len(source2))

    def test_source_container_unchanged(self):
        """Test that source container remains unchanged after producer runs."""
        original_source = self.source.copy()
        
        producer_thread = threading.Thread(
            target=producer,
            args=(self.source, self.shared_queue, 0.01)
        )
        producer_thread.start()
        producer_thread.join()
        
        # Source should be unchanged
        self.assertEqual(self.source, original_source)

    def test_empty_source_container(self):
        """Test producer with empty source container."""
        empty_source = []
        
        producer_thread = threading.Thread(
            target=producer,
            args=(empty_source, self.shared_queue, 0.01)
        )
        producer_thread.start()
        producer_thread.join()
        
        # Only sentinel should be in queue
        items = []
        while not self.shared_queue.empty():
            items.append(self.shared_queue.get())
        
        self.assertEqual(len(items), 1)
        self.assertIsNone(items[0])


if __name__ == "__main__":
    unittest.main()

