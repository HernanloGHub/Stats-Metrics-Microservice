import requests

BASE_URL = "http://127.0.0.1:5001"


def send_calculate_request(label, payload):
    """Send a POST request to /calculate and print the response."""
    print(f"--- {label} ---")
    response = requests.post(f"{BASE_URL}/calculate", json=payload)
    print("Status Code:", response.status_code)
    print("Response:", response.json())
    print()


def main():
    """Run health check and sample valid or invalid requests against the microservice."""
    # 1. Check if the server is running
    print("--- Health Check ---")
    health = requests.get(f"{BASE_URL}/health")
    print("Status Code:", health.status_code)
    print("Response:", health.json())
    print()

    # 2. Valid request
    send_calculate_request("Valid Numbers", {"values": [10, 20, 70]})

    # 3. Edge case all zeros to makes sure it doesn't divide by zero
    send_calculate_request("All Zeros", {"values": [0, 0, 0]})

    # 4. Invalid request: empty list
    send_calculate_request("Empty List (Expect 400)", {"values": []})

    # 5. Invalid request: string inside list
    send_calculate_request("Non-Numeric Value (Expect 400)", {"values": [10, "abc"]})


if __name__ == "__main__":
    main()