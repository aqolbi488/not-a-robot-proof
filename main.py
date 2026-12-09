import os

LINE = "I apologized out loud to my kitchen chair for the third time this week after kicking it barefoot at 2 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
