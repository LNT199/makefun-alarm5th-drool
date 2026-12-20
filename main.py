import os

ENTRY = "Fifth snooze, so I texted your boss a photo of you drooling on me. He replied: 'Promote the clock.'"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
