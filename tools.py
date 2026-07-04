"""
The agent's tools: plain Python functions that call the Duffel flight API.
"""

import requests
import config


def _duffel_headers():
    return {
        "Authorization": f"Bearer {config.DUFFEL_API_KEY}",
        "Duffel-Version": "v2",
        "Content-Type": "application/json",
    }


def search_flights(origin, destination, departure_date, passengers=1):
    payload = {
        "data": {
            "slices": [
                {"origin": origin, "destination": destination, "departure_date": departure_date}
            ],
            "passengers": [{"type": "adult"} for _ in range(passengers)],
            "cabin_class": "economy",
        }
    }
    resp = requests.post(
        f"{config.DUFFEL_BASE_URL}/air/offer_requests?return_offers=true",
        headers=_duffel_headers(),
        json=payload,
        timeout=30,
    )
    resp.raise_for_status()
    offers = resp.json()["data"]["offers"][:5]

    return [
        {
            "offer_id": o["id"],
            "airline": o["owner"]["name"],
            "price": str(o["total_amount"]) + " " + o["total_currency"],
            "departure": o["slices"][0]["segments"][0]["departing_at"],
            "arrival": o["slices"][0]["segments"][-1]["arriving_at"],
            "stops": len(o["slices"][0]["segments"]) - 1,
            "passenger_ids": [p["id"] for p in o.get("passengers", [])],
        }
        for o in offers
    ]


def create_booking(offer_id, passenger_details):
    payload = {
        "data": {
            "selected_offers": [offer_id],
            "passengers": passenger_details,
            "type": "hold",
        }
    }
    resp = requests.post(
        f"{config.DUFFEL_BASE_URL}/air/orders",
        headers=_duffel_headers(),
        json=payload,
        timeout=30,
    )
    if resp.status_code >= 400:
        raise Exception(f"Duffel error {resp.status_code}: {resp.text}")
    return resp.json()["data"]


TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "search_flights",
            "description": "Search for available flights between two airports on a given date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {"type": "string", "description": "Origin airport IATA code, e.g. BLR"},
                    "destination": {"type": "string", "description": "Destination airport IATA code, e.g. DEL"},
                    "departure_date": {"type": "string", "description": "YYYY-MM-DD"},
                    "passengers": {"type": "integer", "description": "Number of adult passengers", "default": 1},
                },
                "required": ["origin", "destination", "departure_date"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_booking",
            "description": "Book a specific flight offer once the user has confirmed price, timing, and passenger details.",
            "parameters": {
                "type": "object",
                "properties": {
                    "offer_id": {"type": "string"},
                    "passenger_details": {
                        "type": "array",
                        "items": {"type": "object"},
                        "description": "One object per passenger with name, DOB, contact info",
                    },
                },
                "required": ["offer_id", "passenger_details"],
            },
        },
    },
]

TOOL_FUNCTIONS = {
    "search_flights": search_flights,
    "create_booking": create_booking,
}