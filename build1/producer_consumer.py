import threading
import queue
import time


def producer(source_container, shared_queue, delay=0.1):

    print("Producer: Starting to produce items...")
    
    # Loop through all items in source container
    for item in source_container:
        print(f"Producer: Attempting to add item {item} to queue (current size: {shared_queue.qsize()})...")
        shared_queue.put(item)  # This will block if queue is full
        print(f"Producer: ✓ Item {item} added to queue. Queue size: {shared_queue.qsize()}")
        time.sleep(delay)  # Simulate work being done
    
    # Signal completion by putting sentinel value
    print("Producer: Finished producing all items. Sending completion signal...")
    shared_queue.put(None)
    print("Producer: Done!")


def consumer(shared_queue, destination_container, delay=0.1):

    print("Consumer: Starting to consume items...")
    
    # Loop until we receive the sentinel value (None)
    while True:
        print(f"Consumer: Waiting for item (queue size: {shared_queue.qsize()})...")
        item = shared_queue.get()  # This will block if queue is empty
        print(f"Consumer: ✓ Received item from queue (queue size: {shared_queue.qsize()})")
        
        # Check for sentinel value indicating completion
        if item is None:
            print("Consumer: Received completion signal. Stopping...")
            shared_queue.task_done()  # Mark the sentinel as processed
            break
        
        # Process the item
        destination_container.append(item)
        print(f"Consumer: ✓ Consumed and stored item {item}. Queue size: {shared_queue.qsize()}")
        shared_queue.task_done()  # Mark task as done
        time.sleep(delay)  # Simulate work being done
    
    print("Consumer: Done!")


def main():

    # Initialize data containers
    source = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    destination = []
    
    # Create shared queue with maxsize to show blocking behavior
    shared_queue = queue.Queue(maxsize=5)
    
    print("=" * 60)
    print("PRODUCER-CONSUMER PATTERN DEMONSTRATION")
    print("=" * 60)
    print(f"Source container: {source}")
    print(f"Queue maxsize: {shared_queue.maxsize}")
    print("Producer delay: 0.05s (faster - will fill queue)")
    print("Consumer delay: 0.3s (slower - will demonstrate blocking)")
    print("=" * 60)
    print()
    
    # Create producer and consumer threads
    # Producer is faster (0.05s delay) and consumer is slower (0.3s delay) to show blocking behavior
    producer_thread = threading.Thread(
        target=producer,
        args=(source, shared_queue, 0.05)
    )
    
    consumer_thread = threading.Thread(
        target=consumer,
        args=(shared_queue, destination, 0.3)
    )
    
    # Start both threads
    print("Starting producer and consumer threads...")
    print()
    producer_thread.start()
    consumer_thread.start()
    
    # Wait for both threads to complete
    producer_thread.join()
    consumer_thread.join()
    
    # Wait for all items in queue to be processed
    shared_queue.join()
    
    # Display final results
    print()
    print("=" * 60)
    print("FINAL RESULTS")
    print("=" * 60)
    print(f"Source container (unchanged): {source}")
    print(f"Destination container: {destination}")
    print(f"Queue size: {shared_queue.qsize()}")
    print(f"All items transferred: {len(source) == len(destination)}")
    print("=" * 60)


if __name__ == "__main__":
    main()

