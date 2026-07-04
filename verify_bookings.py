"""
Standalone script to directly check what orders exist in your Duffel account.
Run with: python verify_bookings.py
This bypasses the dashboard entirely and asks Duffel's API directly.
"""

import requests
import config

resp = requests.get(
    f"{config.DUFFEL_BASE_URL}/air/orders",
    headers={
        "Authorization": f"Bearer {config.DUFFEL_API_KEY}",
        "Duffel-Version": "v2",
    },
)

if resp.status_code != 200:
    print(f"Error {resp.status_code}: {resp.text}")
else:
    orders = resp.json()["data"]
    print(f"\nFound {len(orders)} order(s) in your Duffel account:\n")
    for o in orders:
        print(f"- Booking reference: {o['booking_reference']}")
        print(f"  Order ID: {o['id']}")
        print(f"  Passenger: {o['passengers'][0]['given_name']} {o['passengers'][0]['family_name']}")
        print(f"  Route: {o['slices'][0]['origin']['iata_code']} -> {o['slices'][0]['destination']['iata_code']}")
        print(f"  Total: {o['total_amount']} {o['total_currency']}")
        print()