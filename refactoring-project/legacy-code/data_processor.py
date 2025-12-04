"""
Legacy Data Processor - Inefficient and poorly organized

Issues: inefficient algorithms, no caching, repeated file I/O, no error handling
"""

import json
import time

class DataProcessor:
    def __init__(self):
        self.data = []

    def load_data(self, filename):
        """Load data from JSON file - inefficiently!"""
        # No error handling
        with open(filename, 'r') as f:
            self.data = json.load(f)
        return len(self.data)

    def process_all(self, filename):
        """Process all data - very inefficient!"""
        results = []

        # Loads file every time! (should cache)
        count = self.load_data(filename)

        for i in range(len(self.data)):
            # Inefficient indexing instead of iteration
            item = self.data[i]

            # Process each item
            processed = self.process_item(item)
            results.append(processed)

            # Save after EVERY item (very slow!)
            self.save_results(results, 'output.json')

        return results

    def process_item(self, item):
        """Process a single item - with unnecessary complexity."""
        result = {}

        # Inefficient string concatenation
        result['id'] = str(item.get('id', '')) + '_processed'

        # Inefficient value checking
        if 'value' in item:
            val = item['value']
            # No validation
            result['value'] = val * 2

        # Inefficient list operations
        if 'tags' in item:
            tags = item['tags']
            new_tags = []
            for tag in tags:
                # Repeated append (should use list comprehension)
                new_tags.append(tag.upper())
            result['tags'] = new_tags

        # Simulate slow processing
        time.sleep(0.01)

        return result

    def save_results(self, results, filename):
        """Save results - called too frequently!"""
        # No error handling
        with open(filename, 'w') as f:
            json.dump(results, f)

    def find_by_id(self, data_id, filename):
        """Find item by ID - very inefficient!"""
        # Loads entire file just to find one item!
        self.load_data(filename)

        # Linear search (no indexing)
        for item in self.data:
            if str(item.get('id', '')) == str(data_id):
                return item

        return None

    def filter_by_value(self, min_value, filename):
        """Filter by value - inefficient!"""
        # Loads file again!
        self.load_data(filename)

        results = []
        # Inefficient filtering
        for i in range(len(self.data)):
            if 'value' in self.data[i]:
                if self.data[i]['value'] >= min_value:
                    results.append(self.data[i])

        return results

    def get_statistics(self, filename):
        """Calculate statistics - loads file yet again!"""
        self.load_data(filename)

        total = 0
        count = 0

        # Inefficient aggregation
        for item in self.data:
            if 'value' in item:
                total = total + item['value']
                count = count + 1

        if count == 0:
            return {'average': 0, 'count': 0}

        average = total / count

        return {
            'average': average,
            'count': count,
            'total': total
        }

# Usage example
if __name__ == "__main__":
    processor = DataProcessor()

    # Sample data file
    sample_data = [
        {'id': 1, 'value': 10, 'tags': ['important', 'urgent']},
        {'id': 2, 'value': 20, 'tags': ['normal']},
        {'id': 3, 'value': 15, 'tags': ['important']},
    ]

    # Create sample file
    with open('sample_data.json', 'w') as f:
        json.dump(sample_data, f)

    # Process (inefficiently!)
    print("Processing data...")
    start = time.time()
    results = processor.process_all('sample_data.json')
    end = time.time()

    print(f"Processed {len(results)} items in {end-start:.2f}s")
    print(f"Results saved to output.json")

    # Find item (inefficiently!)
    item = processor.find_by_id(2, 'sample_data.json')
    print(f"\nFound item: {item}")

    # Get statistics (inefficiently!)
    stats = processor.get_statistics('sample_data.json')
    print(f"\nStatistics: {stats}")
