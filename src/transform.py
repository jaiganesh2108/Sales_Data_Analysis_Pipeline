import pandas as pd

def transform_data(df):

    #Remove duplicate data
    df = df.drop_duplicates()

    #Remove duplicate IDs
    df = df.drop_duplicates(subset='order_id', keep='first')

    #Convert columns into correct data types

    df['order_date'] = pd.to_datetime(
        df['order_date'], 
        errors='coerce'
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"],
        errors="coerce"
    )

    # Remove records with missing values
    df = df.dropna(subset = ['order_id', 'order_date', 'customer_id', 'product', 'quantity', 'unit_price'])

    # validate numeric columns to ensure they are non-negative
    df = df[(df['quantity'] > 0) & (df['unit_price'] >= 0)]

    # handle missing regions by filling them with 'Unknown'
    df['region'] = df['region'].fillna('unknown')

    #Calculate total sales amount
    df['total_amount'] = df['quantity'] * df['unit_price']

    # Convert date into mysql compatible date format
    df['order_date'] = df['order_date'].dt.date

    print("Data transformation completed successfully!")
    print("Records after transformation:", len(df))

    return df

