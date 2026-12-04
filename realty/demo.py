from realty.listings import Listing
from realty.valuation import estimate

INVENTORY = [
    Listing("L1", "Austin", 3, 2, 1600, 520000),
    Listing("S1", "Austin", 3, 2, 1500, 480000, sold=True),
    Listing("S2", "Austin", 4, 2.5, 1800, 610000, sold=True),
    Listing("S3", "Dallas", 3, 2, 1550, 390000, sold=True),
]

def main():
    print(estimate(INVENTORY[0], INVENTORY))

if __name__ == "__main__":
    main()
