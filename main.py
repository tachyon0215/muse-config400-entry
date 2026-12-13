import os

LINE = "Hello world was ready in line one; the other 399 lines are load-bearing job security."

def main():
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
