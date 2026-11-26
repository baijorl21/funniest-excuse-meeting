import os

EXCUSE = "Can't make it — my 'sounds good' in the thread was my entire contribution, and I stand by it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
