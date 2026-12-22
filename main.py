import os

ENTRY = "To: Me, age 40. From: Me, age 12. Inside is the toy train you swore you'd never outgrow. You owe me 28 years, coward."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
