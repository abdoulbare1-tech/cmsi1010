import matplotlib.pyplot as plt
from collections import Counter
with open('farmers_markets.csv', 'r') as file:
    for line in file:
        print(line.strip())
import csv

with open('farmers_markets.csv', 'r') as file:
    markets = [row for row in csv.DictReader(file)]


def california_market_names():
    return [m['MarketName'] for m in markets if m['State'] == 'California']


def alaska_market_names():
    return [m['MarketName'] for m in markets if m['State'] == 'Alaska']


def market_names_in_state(state):
    return [m['MarketName'] for m in markets if m['State'] == state]


def markets_selling_nuts():
    return [m for m in markets if m['Nuts'] == 'Y']


def markets_in_maine_selling_nuts_but_not_seafood():
    return [
        m
        for m in markets
        if m['State'] == 'Maine' and m['Nuts'] == 'Y' and m['Seafood'] == 'N'
    ]


def markets_with_you_tube_west_of_100():
    return [
        (m['MarketName'], m['street'], m['city'], m['zip'])
        for m in markets
        if float(m['x']) < -100 and m['Youtube'] != ''
    ]


def market_counts_by_state():
    state_counts = {}
    for m in markets:
        state = m['State']
        state_counts[state] = state_counts.get(state, 0) + 1
    return state_counts


def state_with_most_markets():
    state_counts = market_counts_by_state()
    return max(state_counts, key=state_counts.get)


def market_counts_by_state():
    return dict(Counter(m['State'] for m in markets))


def state_with_highest_snap_percentage():
    state_counts = Counter()
    snap_counts = Counter()

    for market in markets:
        state = market['State']
        state_counts[state] += 1

        if market['SNAP'] == 'Y':
            snap_counts[state] += 1

    percentages = {
        state: snap_counts[state] / state_counts[state] * 100
        for state in state_counts
    }

    return max(percentages, key=percentages.get)


def average_markets_per_state():
    state_counts = market_counts_by_state()
    return sum(state_counts.values()) / len(state_counts)


def most_common_products():
    product_columns = [
        'Organic', 'Tofu', 'Bakedgoods', 'Cheese', 'Crafts',
        'Flowers', 'Eggs', 'Seafood', 'Herbs', 'Vegetables',
        'Honey', 'Jams', 'Maple', 'Meat', 'Nursery', 'Nuts',
        'Plants', 'Poultry', 'Prepared', 'Soap', 'Trees', 'Wine',
        'Coffee', 'Beans', 'Fruits', 'Grains', 'Juices',
        'Mushrooms', 'PetFood', 'WildHarvested'
    ]

    product_counts = Counter()

    for market in markets:
        for product in product_columns:
            if market[product] == 'Y':
                product_counts[product] += 1

    return product_counts.most_common(5)


def cities_with_multiple_markets():
    city_counts = Counter(
        (m['city'], m['State']) for m in markets
    )

    return {
        city: count
        for city, count in city_counts.items()
        if count > 1
    }


def plot_market_histogram():
    state_counts = market_counts_by_state()
    plt.bar(state_counts.keys(), state_counts.values())
    plt.xticks(rotation=90)
    plt.xlabel('State')
    plt.ylabel('Number of Farmers Markets')
    plt.title('Farmers Markets by State')
    plt.tight_layout()
    plt.show()


print(cities_with_multiple_markets())
print(state_with_most_markets())
print(average_markets_per_state())
print(state_with_highest_snap_percentage())
print(most_common_products())
