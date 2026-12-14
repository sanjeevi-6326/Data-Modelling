"""Generate a sample sales dataset as a star schema and check every relationship."""
import csv, random
from datetime import date, timedelta

random.seed(7)

def save(name, header, rows):
    with open(f"data/{name}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

dates = [date(2026, 1, 1) + timedelta(i) for i in range(365)]
dim_date = [(int(d.strftime("%Y%m%d")), d.isoformat(), d.year, d.month, d.strftime("%b"), (d.month - 1)//3 + 1) for d in dates]
dim_product = [(1,"Laptop","Computers",45000),(2,"Tablet","Computers",22000),(3,"Phone","Mobiles",18000),(4,"Headphones","Accessories",2500)]
dim_customer = [(i, f"Customer {i:02d}", random.choice(["Retail","Business"])) for i in range(1, 31)]
dim_region = [(1,"North"),(2,"South"),(3,"East"),(4,"West")]

fact = []
for sale_id in range(1, 501):
    p = random.choice(dim_product); q = random.randint(1, 5)
    fact.append((sale_id, random.choice(dim_date)[0], p[0], random.choice(dim_customer)[0], random.choice(dim_region)[0], q, q * p[3]))

save("dim_date", ["DateKey","Date","Year","MonthNo","Month","Quarter"], dim_date)
save("dim_product", ["ProductKey","Product","Category","UnitPrice"], dim_product)
save("dim_customer", ["CustomerKey","Customer","Segment"], dim_customer)
save("dim_region", ["RegionKey","Region"], dim_region)
save("fact_sales", ["SaleID","DateKey","ProductKey","CustomerKey","RegionKey","Quantity","Amount"], fact)

for col, dim in [(1, dim_date), (2, dim_product), (3, dim_customer), (4, dim_region)]:
    keys = [r[0] for r in dim]
    assert len(keys) == len(set(keys)), "duplicate dimension key"
    assert all(r[col] in keys for r in fact), "orphan key in fact table"
print("All keys are unique and every fact row has a match.")
