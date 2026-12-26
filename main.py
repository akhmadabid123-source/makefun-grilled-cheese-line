import os

TEXT = (
    "Mayo edge to edge on 2 sourdough slices; grated cheddar and Gruyère to "
    "the crust; covered, low heat, 3 minutes a side till deep gold; rest "
    "1 minute, slice — grated cheese melts before bread burns."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
