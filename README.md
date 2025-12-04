# Intuit Build Challenge

This repository contains implementations for the Intuit Build Challenge, demonstrating various programming concepts and patterns.

## Repository Structure

```
.
├── build1/          # Producer-Consumer Pattern with Thread Synchronization
│   ├── producer_consumer.py
│   ├── test_producer_consumer.py
│   ├── README.md
│   └── sample_output.txt
├── build2/          # Sales Data Analysis with Functional Programming
│   ├── sales_analysis.py
│   ├── test_sales_analysis.py
│   ├── sales_data.csv
│   ├── README.md
│   └── sample_output.txt
└── README.md         # This file
```

## Builds

### Build 1: Producer-Consumer Pattern

**Location**: `build1/`

**Description**: Implementation of a classic producer-consumer pattern demonstrating thread synchronization, concurrent programming, blocking queues, and wait/notify mechanisms.

**Key Features**:
- Thread-safe queue operations
- Blocking behavior when queue is full/empty
- Producer-consumer coordination
- Complete unit test coverage

See [build1/README.md](build1/README.md) for detailed documentation.

### Build 2: Sales Data Analysis with Functional Programming

**Location**: `build2/`

**Description**: Data analysis application demonstrating functional programming, stream operations, data aggregation, and lambda expressions on CSV sales data.

**Key Features**:
- Functional programming with lambda expressions
- Stream operations through method chaining
- Data aggregation and grouping operations
- Comprehensive sales analytics

See [build2/README.md](build2/README.md) for detailed documentation.

## Requirements

- Python 3.6 or higher
- **Build 1**: No external dependencies (uses only Python standard library)
- **Build 2**: pandas library (`pip install pandas`)

## Quick Start

Each build is self-contained. Navigate to the build directory and follow the instructions in its README:

**Build 1:**
```bash
cd build1
python producer_consumer.py
python test_producer_consumer.py
```

**Build 2:**
```bash
cd build2
pip install pandas  # If not already installed
python sales_analysis.py
python test_sales_analysis.py
```

## Testing

Each build includes comprehensive unit tests. Run tests for a specific build:

**Build 1:**
```bash
cd build1
python test_producer_consumer.py
```

**Build 2:**
```bash
cd build2
python test_sales_analysis.py
```

## AI Usage

- I used AI as outlined in each individual README file within each build. 
- I then also used it to formulate this final README.