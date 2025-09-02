# test_request.py
import requests

normal_data = {
    "responses": [
        {
            "student_id": "S001",
            "name": "Mohnish",
            "answers": {
                "Q1": "I really like cultural events and want more workshops.",
                "Q2": "We need better labs and internet.",
                "time_taken_sec": 100
            }
        }
    ]
}

anomalous_data = {
    "responses": [
        {
            "student_id": "S002",
            "name": "BotUser",
            "answers": {
                "Q1": "YES YES YES I LIKE EVERYTHING ...",
                "Q2": "GOOD GOOD GOOD ...",
                "time_taken_sec": 15
            }
        }
    ]
}

print("🟢 Testing Normal Response:")
response = requests.post("http://localhost:5000/analyze", json=normal_data)
print(response.json())

print("\n🔴 Testing TRUE Anomalous Response:")
response = requests.post("http://localhost:5000/analyze", json=anomalous_data)
print(response.json())