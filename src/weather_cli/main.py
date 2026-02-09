import argparse


def recommendation(temp_c: float, rain: bool) -> str:
    if rain and temp_c < 10:
        return "Nimm eine warme, wasserdichte Jacke mit."
    if rain:
        return "Nimm einen Regenschirm mit."
    if temp_c < 5:
        return "Zieh dich sehr warm an."
    if temp_c < 15:
        return "Eine leichte Jacke reicht."
    return "T-Shirt-Wetter."


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple weather recommendation CLI")
    parser.add_argument("--temp", type=float, required=True, help="Temperature in °C")
    parser.add_argument("--rain", action="store_true", help="Set if rain is expected")
    args = parser.parse_args()
    print(recommendation(args.temp, args.rain))


if __name__ == "__main__":
    main()
