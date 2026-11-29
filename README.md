# Stats-Metrics-Microservice

The Stats & Metrics Calculator microservice takes a list of numbers and returns structured JSON with the count, total, average, and each item's percentage of the total. It has two endpoints: /calculate computes the stats for a list of numbers, and /health confirms that the service is running. Invalid inputs, such as empty lists or non-numeric values, are rejected with a clear error message so the calling program can handle them without the service crashing.

**Setup & Installation**

1. Clone the repository and open the project folder:

```bash
git clone https://github.com/HernanloGHub/Stats-Metrics-Microservice.git
cd Stats-Metrics-Microservice
```

2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Start the microservice:

```bash
python stats_app.py
```

The server will run locally at [http://127.0.0.1:5001](http://127.0.0.1:5001).

**Communication Pipe**

REST API (HTTP requests with JSON responses)

**Request Data**

The microservice runs on its own and listens on a port (for example, http://localhost:5001). To calculate stats, the main program sends a POST request to /calculate with a JSON body containing a non-empty list of numbers under the key "values". To check if the service is running, it sends a GET request to /health.

**Request example**

```python
import requests

url = "http://localhost:5001/calculate"
request_body = {
    "values": [10, 20, 70]
}

response = requests.post(url, json=request_body)
```

**Receive Data**

The microservice sends back an HTTP response with a JSON body. If the request is valid, the microservice returns a 200 OK response containing count, total, average, and a percentages list showing each value's percentage of the total (if the total is 0, each percentage returns 0.0). If the request cannot be processed, such as when the JSON body is missing, the list is empty, or an item is not a number, the microservice returns a 400 Bad Request response with an error message.

**Receive Example**

```python
response_data = response.json()

if response.status_code == 200:
    print("Count:", response_data["count"])
    print("Total:", response_data["total"])
    print("Average:", response_data["average"])
    print("Percentages:", response_data["percentages"])
else:
    print("Request failed:", response_data["error"])
```

**Testing**

With `stats_app.py` running in one terminal, run the sample test client in a second terminal:

```bash
python test_client.py
```