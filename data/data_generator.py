import csv
import random
from datetime import datetime, timedelta

def generate_forex_csv(filename="EURUSD_1H.csv", rows=1000):
    start_time = datetime(2026, 1, 20, 0, 0)

    price = 1.1730  # starting price (from your dataset)

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        # header
        writer.writerow(["Time", "Open", "High", "Low", "Close", "Volume"])

        for i in range(rows):
            open_price = price

            # simulate realistic movement
            change = random.uniform(-0.0030, 0.0030)
            close_price = round(open_price + change, 5)

            high_price = round(max(open_price, close_price) + random.uniform(0.0001, 0.0015), 5)
            low_price = round(min(open_price, close_price) - random.uniform(0.0001, 0.0015), 5)

            volume = random.randint(2000, 5000)

            writer.writerow([
                start_time.strftime("%Y-%m-%d %H:%M"),
                round(open_price, 5),
                high_price,
                low_price,
                close_price,
                volume
            ])

            price = close_price
            start_time += timedelta(hours=1)

    print(f"CSV generated: {filename}")
    
generate_forex_csv(rows=1000)