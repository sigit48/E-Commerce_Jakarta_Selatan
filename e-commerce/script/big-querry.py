import pandas as pd
import numpy as np
import re

df = pd.read_csv(r"C:\Users\LENOVO\Documents\DATA ANALYST\e-commerce\Ecommerce_DBS.csv")

df['Purchase Date'] = pd.to_datetime(df['Purchase Date'], dayfirst=True, errors='coerce')

cities_map = ['JAKARTA SELATAN', 'jaksel', 'Bogor', 'BEKASI', 'Tangerang', 'Depok']
df['City'] = np.random.choice(cities_map, size=len(df))

city_correction = {
    'jaksel' : 'JAKARTA SELATAN',
    'jkt selatan' : 'JAKARTA SELATAN',
    'tangerang kota' : 'TANGERANG'
}
df['City'] = df['City'].replace(city_correction).str.upper()

state_map = {
    'DEPOK' : 'Jawa Barat',
    'BEKASI' : 'Jawa Barat',
    'JAKARTA SELATAN' : 'DKI Jakarta',
    'BOGOR' : 'Jawa Barat',
    'TANGERANG' : 'Banten'
}
df['State'] = df['City'].str.upper().map(state_map)
df['Country'] = 'Indonesia'

duplicates = df.sample(frac=0.05)
df = pd.concat([df, duplicates], ignore_index=True)

df['Shipping_Cost'] = df['Total Purchase Amount'] * 0.1
df.loc[df.sample(frac=0.03).index, 'Shipping_Cost'] = np.nan

outlier_idx = df.sample(n=10).index
df.loc[outlier_idx, 'Shipping_Cost'] = 1000000

rupiah_cols = ['Product Price', 'Total Purchase Amount', 'Shipping_Cost']
for col in rupiah_cols: 
    df[col] = df[col] * 16000

# cleaning

df = df.drop_duplicates().reset_index(drop=True)

city_correction = {
    'jkt selatan': 'JAKARTA SELATAN',
    'JakSel': 'JAKARTA SELATAN',
    'Tangerang Kota': 'TANGERANG'
}

df['City'] = df['City'].replace(city_correction).str.upper() 

df['Shipping_Cost'] = df['Shipping_Cost'].fillna(df.groupby('City')['Shipping_Cost'].transform('median'))

df = df[df['Shipping_Cost'] <= 500000]

df = df.dropna(subset=['Purchase Date'])
df['Purchase Date'] = df['Purchase Date'].dt.strftime('%Y-%m-%d')

print(df.head())
df.to_csv('cleaned_ecommerce_data.csv', index=False)
print("File berhsail tersimpan")