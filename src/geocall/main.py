from .tracker import track_number
from .config import load_config


def print_result(result: dict, output_format: str):
    if "error" in result:
        print(f"\n❌ Error: {result['error']}")
        return

    if output_format == "json":
        import json
        print(json.dumps(result, indent=2))
        return

    print("\n📍 GeoCall Locator Result")
    print("-" * 30)
    for key, value in result.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def main():
    config = load_config()

    print(f"\n📞 {config['app']['name']} v{config['app']['version']}")
    print("Enter phone number with country code (example: +919876543210)")

    phone_number = input("\nNumber: ").strip()
    result = track_number(phone_number)

    print_result(result, config["output"]["format"])


if __name__ == "__main__":
    main()
