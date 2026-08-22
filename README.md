i create an class book to see how the len() function work so i add on the class the pages and title and return len as number of pages 
now i will try to use iter() and next() function 
so there are iterable object which is an object that can be loop on it
and there is iterator object which is an object that gives you an value once at a time and it remmember it state 
so i make an book_iterator class that inherit from iterator and get the value from the book object by using __next__ function 
So here is an important useful of iter() and next() function 
 1. Fetching Only the First Match (Performance Optimization)If you need to find just one item from a large dataset that meets a condition, a for loop will waste cycles unless you manually break. Using a generator expression with next() lets you grab the first match instantly and stop.
# Real-life: Finding a specific user profile from a massive list
users = [{"id": 1, "role": "user"}, {"id": 2, "role": "admin"}, {"id": 3, "role": "user"}]

# Grab the first admin profile or return a default value if not found
first_admin = next((u for u in users if u["role"] == "admin"), None)
print(first_admin)  # Output: {'id': 2, 'role': 'admin'}

2. Skipping a Header Line in CSV Data ProcessingWhen parsing large files (like server logs or transactional CSV data), you usually want to treat the first row differently (e.g., store headers) and then process the remaining millions of lines without checking if index == 0 on every single iteration.python# Real-life: Stream processing a massive analytics file
with open("large_dataset.csv", "r") as file:
    file_iterator = iter(file)
    
    # 1. Grab and separate the header row
    header = next(file_iterator).strip().split(",")
    
    # 2. Seamlessly continue to process the rest of the body rows
    for row in file_iterator:
        process_data(row)

3. Reading Continuous Network or Sensor StreamsWhen dealing with infinite data streams (like IoT sensor readings, live financial stock tickers, or WebSocket packets), you cannot load the data into a traditional sequence or list. The iter() function has a special 2-argument sentinel format built specifically for this purpose. It will continually pull the next piece of data until a specific stop signal (sentinel) is received.

import random

# Simulating a live network socket data stream
def receive_network_packet():
    return random.choice(["DATA_OK", "DATA_OK", "DISCONNECT"])

# Real-life: Keep pulling data stream until 'DISCONNECT' string is caught
stream_iterator = iter(receive_network_packet, "DISCONNECT")

for packet in stream_iterator:
    print(f"Processing network package: {packet}")

4. Splitting Data into Fixed-Sized Chunks (Batching)When pushing data to third-party APIs or running machine learning training models, you often need to bundle data into explicit chunk sizes (e.g., processing 100 rows at a time). Passing the same iterator to a zip operation multiple times elegantly partitions your data.

# Real-life: Preparing items for a batched API upload
data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
data_iterator = iter(data)

# Create an iterator of zip tuples of size 3
batches = zip(*[data_iterator] * 3)

print(list(batches))  # Output: [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
