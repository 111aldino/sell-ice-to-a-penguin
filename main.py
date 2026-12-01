import os

PITCH = "Your tuxedo says 'waiter,' darling — add sculpted ice cufflinks and it says 'owner of the restaurant.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
