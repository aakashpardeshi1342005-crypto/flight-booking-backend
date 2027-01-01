
import requests
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "http://127.0.0.1:8000"

USER_A_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI0IiwiZXhwIjoxNzk4MzAzMzg5fQ.NX0_oawEQ2JUtk7OkZB8PJncXfrmfa5-7xQ3-Nvfew4"
USER_B_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI1IiwiZXhwIjoxNzk4MzAzMzA4fQ.z4ZJpaiMu6ASRz4l4-_wKrbK2DOYfwQijt9cTp0a64M"

FLIGHT_ID = 10
SEATS_TO_BOOK = 2


def book_flight(token):

    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        "flight_id": FLIGHT_ID,
        "seats_booked": SEATS_TO_BOOK
    }

    response = requests.post(
        f"{BASE_URL}/bookings/",
        headers=headers,
        json=data
    )

    return response


# Execute both booking requests
with ThreadPoolExecutor(max_workers=2) as executor:

    future_a = executor.submit(book_flight, USER_A_TOKEN)
    future_b = executor.submit(book_flight, USER_B_TOKEN)

    response_a = future_a.result()
    response_b = future_b.result()


# Print both responses
print("User A:", response_a.status_code, response_a.text)
print("User B:", response_b.status_code, response_b.text)
