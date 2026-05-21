print("hello world")
import pandas as pd
data = {
    "Stock": ["AAPL", "MSFT", "GOOGL"],
    "Price": [210, 450, 175]
}
df = pd.DataFrame(data)
print(df)
