# Build 1: Producer-Consumer Pattern with Thread Synchronization

## Overview

This implementation demonstrates a classic producer-consumer pattern using Python's threading and queue modules. The program simulates concurrent data transfer between a producer thread that reads from a source container and places items into a shared queue, and a consumer thread that reads from the queue and stores items in a destination container.

## Testing Objectives

- ✅ **Thread synchronization**: Producer and consumer threads coordinate through a thread-safe queue
- ✅ **Concurrent programming**: Both threads execute simultaneously
- ✅ **Blocking queues**: Queue blocks producer when full and consumer when empty
- ✅ **Wait/Notify mechanism**: Internal condition variables handle thread communication

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library: `threading`, `queue`, `time`)

## Setup Instructions

1. Navigate to the `build1` directory:
   ```bash
   cd build1
   ```

2. Run the program:
   ```bash
   python producer_consumer.py
   ```

3. Run unit tests:
   ```bash
   python test_producer_consumer.py
   ```

## How It Works

### Architecture

- **Producer Thread**: Reads items from a source list and places them into a shared queue
- **Consumer Thread**: Reads items from the queue and stores them in a destination list
- **Shared Queue**: Thread-safe blocking queue with a maximum size of 5 items
- **Sentinel Value**: `None` is used to signal completion from producer to consumer

### Key Features

1. **Thread-Safe Queue**: Uses `queue.Queue` which provides built-in thread synchronization
2. **Blocking Behavior**: 
   - Producer blocks when queue is full (maxsize=5)
   - Consumer blocks when queue is empty
3. **Completion Signaling**: Producer sends `None` as a sentinel value to indicate all items have been produced
4. **Delays**: 
   - Producer delay: 0.05s (faster)
   - Consumer delay: 0.3s (slower)
   - I had initially kept the same delays, but then changed them so that the delays demonstrate blocking behavior when queue fills up

### Code Structure

- `producer()`: Function that produces items and adds them to the queue
- `consumer()`: Function that consumes items from the queue
- `main()`: Orchestrates thread creation, execution, and result display

## Sample Output

The program outputs detailed information about:
- Producer activity (attempting to add items, successful additions)
- Consumer activity (waiting for items, consuming items)
- Queue size changes
- Blocking behavior when queue is full
- Final results showing all items transferred

See `sample_output.txt` for a complete example of the program output.

## Unit Tests

The test suite (`test_producer_consumer.py`) includes tests for:

- ✅ Producer adds all items to queue
- ✅ Consumer processes all items from queue
- ✅ Full producer-consumer integration
- ✅ Queue blocking when full
- ✅ Queue blocking when empty
- ✅ Sentinel value stops consumer
- ✅ Thread safety with multiple producers/consumers
- ✅ Source container remains unchanged
- ✅ Empty source container handling

Run tests with:
```bash
python test_producer_consumer.py
```

## Expected Results

- All items from source container are successfully transferred to destination container
- Source container remains unchanged
- Queue is empty at the end
- No data loss or corruption
- Thread synchronization works correctly

## AI Usage

- I used Cursor to create the most part of this README file, as well as to run the unit tests
- I also used Cursor to beautify my output which included; printing back and forth messages between the producer and the consumer to show the thread synchronisation, and printing my final results
- Lastly I used it to polish my comments