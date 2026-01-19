import phonenumbers
from phonenumbers import geocoder, carrier, timezone


def track_number(phone_number: str) -> dict:
    try:
        parsed = phonenumbers.parse(phone_number)

        if not phonenumbers.is_valid_number(parsed):
            return {"error": "Invalid phone number"}

        return {
            "mobile number": phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.E164
            ),
            "country": geocoder.description_for_number(parsed, "en"),
            "timezones": list(timezone.time_zones_for_number(parsed)),
            "carrier": carrier.name_for_number(parsed, "en"),
            "carrier_note": "Carrier based on number prefix. Ported numbers may differ."
        }

    except phonenumbers.NumberParseException as e:
        return {"error": str(e)}
