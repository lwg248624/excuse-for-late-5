import os

LINE = (
    "Sorry I'm late — my neighbor's parrot learned my alarm sound "
    "and has been hitting snooze for me from the balcony all week."
)


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
