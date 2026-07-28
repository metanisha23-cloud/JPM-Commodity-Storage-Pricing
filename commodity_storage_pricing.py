import pandas as pd

# Load natural gas price data
df = pd.read_csv("Nat_Gas.csv")

# Convert Dates column to datetime
df["Dates"] = pd.to_datetime(df["Dates"])

# Create a dictionary of date -> price
price_dict = dict(zip(df["Dates"], df["Prices"]))


def price_storage_contract(
    injection_date,
    withdrawal_date,
    volume,
    storage_cost_per_month,
):
    """
    Calculate the value of a commodity storage contract.
    """

    injection_date = pd.to_datetime(injection_date)
    withdrawal_date = pd.to_datetime(withdrawal_date)

    buy_price = price_dict[injection_date]
    sell_price = price_dict[withdrawal_date]

    months = (
        (withdrawal_date.year - injection_date.year) * 12
        + withdrawal_date.month
        - injection_date.month
    )

    storage_cost = months * storage_cost_per_month

    purchase_cost = buy_price * volume
    revenue = sell_price * volume

    contract_value = revenue - purchase_cost - storage_cost

    return contract_value


# Example
value = price_storage_contract(
    injection_date="2021-06-30",
    withdrawal_date="2021-12-31",
    volume=1000000,
    storage_cost_per_month=100000,
)

print(f"Contract Value: ${value:,.2f}")