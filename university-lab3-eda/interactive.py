"""
Interactive terminal version of Lab 3 (Mexico Housing EDA).

Run it from the VS Code terminal:
    python interactive.py

The user selects a property type and a state by typing a number.
The program then filters the dataset and shows the results.
The original main.py is unchanged.
"""

import os

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "mexico-real-estate-clean.csv")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")


def choose_number(title, options):
    """Show numbered options and return the selected option."""
    while True:
        print(f"\n{title}")
        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        choice = input("Enter your choice: ").strip()

        if choice.isdigit():
            choice_number = int(choice)
            if 1 <= choice_number <= len(options):
                return options[choice_number - 1]

        print("Invalid choice. Please type one of the numbers shown above.")


def show_results(data, property_type, state):
    """Print summary results and save a price histogram."""
    print("\n" + "=" * 55)
    print("RESULTS")
    print("=" * 55)
    print(f"Property type : {property_type}")
    print(f"State         : {state}")
    print(f"Total listings: {len(data)}")

    if data.empty:
        print("No listings found for this selection.")
        return

    print(f"Average area  : {data['area_m2'].mean():,.2f} sq meters")
    print(f"Median area   : {data['area_m2'].median():,.2f} sq meters")
    print(f"Average price : ${data['price_usd'].mean():,.2f}")
    print(f"Median price  : ${data['price_usd'].median():,.2f}")
    print(f"Minimum price : ${data['price_usd'].min():,.2f}")
    print(f"Maximum price : ${data['price_usd'].max():,.2f}")

    os.makedirs(CHARTS_DIR, exist_ok=True)
    chart_file = os.path.join(CHARTS_DIR, "interactive_price_histogram.png")

    plt.figure(figsize=(8, 5))
    plt.hist(data["price_usd"], bins=20, edgecolor="black")
    plt.xlabel("Price [USD]")
    plt.ylabel("Number of listings")
    plt.title(f"Price Distribution\n{property_type} - {state}")
    plt.tight_layout()
    plt.savefig(chart_file, dpi=150)
    plt.close()

    print(f"\nChart saved: {chart_file}")


def main():
    if not os.path.exists(DATA_FILE):
        print("Dataset not found:", DATA_FILE)
        print("Keep interactive.py inside the university-lab3-eda folder.")
        return

    df = pd.read_csv(DATA_FILE)

    print("=" * 55)
    print("MEXICO HOUSING DATA - INTERACTIVE TERMINAL VERSION")
    print("=" * 55)
    print(f"Dataset loaded: {len(df)} listings")

    states = df["state"].value_counts().index.tolist()

    while True:
        property_type = choose_number(
            "Select property type:",
            ["All properties", "House", "Apartment"],
        )

        state = choose_number(
            "Select state:",
            ["All states"] + states,
        )

        filtered = df.copy()

        if property_type != "All properties":
            filtered = filtered[
                filtered["property_type"].str.lower() == property_type.lower()
            ]

        if state != "All states":
            filtered = filtered[filtered["state"] == state]

        show_results(filtered, property_type, state)

        again = choose_number(
            "What do you want to do next?",
            ["Search again", "Exit"],
        )
        if again == "Exit":
            print("\nThank you. Program closed.")
            break


if __name__ == "__main__":
    main()
