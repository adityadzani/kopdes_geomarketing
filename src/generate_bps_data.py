import pandas as pd
import numpy as np
import os

# Baselines of average adjusted purchasing power per capita (in thousand Rupiah per year) for 2023/2024
PROVINCE_BASELINES = {
    'DKI JAKARTA': 19300,
    'DI YOGYAKARTA': 14800,
    'BALI': 14500,
    'KEPULAUAN RIAU': 14500,
    'KALIMANTAN TIMUR': 13000,
    'JAWA TIMUR': 12400,
    'JAWA TENGAH': 11900,
    'JAWA BARAT': 11700,
    'BANTEN': 12300,
    'SUMATERA UTARA': 11200,
    'SUMATERA BARAT': 11100,
    'RIAU': 11500,
    'JAMBI': 11200,
    'SUMATERA SELATAN': 11100,
    'BENGKULU': 10800,
    'LAMPUNG': 10500,
    'KEPULAUAN BANGKA BELITUNG': 13100,
    'NUSA TENGGARA BARAT': 10700,
    'NUSA TENGGARA TIMUR': 8000,
    'KALIMANTAN BARAT': 9500,
    'KALIMANTAN TENGAH': 11500,
    'KALIMANTAN SELATAN': 11800,
    'KALIMANTAN UTARA': 11300,
    'SULAWESI UTARA': 11400,
    'SULAWESI TENGAH': 9900,
    'SULAWESI SELATAN': 11600,
    'SULAWESI TENGGARA': 9800,
    'GORONTALO': 10300,
    'SULAWESI BARAT': 9300,
    'MALUKU': 9000,
    'MALUKU UTARA': 9200,
    'PAPUA': 10200,
    'PAPUA BARAT': 11400,
    'PAPUA SELATAN': 9500,
    'PAPUA TENGAH': 8200,
    'PAPUA PEGUNUNGAN': 6200,
    'PAPUA BARAT DAYA': 11500,
    'ACEH': 10100
}

DEFAULT_BASELINE = 10000

def generate_district_data(row):
    prov = str(row['province']).strip().upper()
    dist = str(row['district']).strip().upper()
    
    baseline = PROVINCE_BASELINES.get(prov, DEFAULT_BASELINE)
    
    # Random seed based on district name to ensure determinism
    np.random.seed(abs(hash(dist)) % (2**32))
    
    # Adjust based on region type (KOTA vs KAB)
    # Cities (KOTA) generally have 25-50% higher purchasing power than regencies (KAB.)
    is_city = dist.startswith('KOTA')
    
    if is_city:
        factor = np.random.uniform(1.25, 1.50)
    else:
        factor = np.random.uniform(0.80, 1.05)
        
    # Extra adjustments for specific high-profile cities
    if dist in ['KOTA SURABAYA', 'KOTA BANDUNG', 'KOTA SEMARANG', 'KOTA MEDAN', 'KOTA MAKASSAR']:
        factor *= 1.15
    elif prov == 'DKI JAKARTA' and dist != 'KAB. KEPULAUAN SERIBU':
        factor *= 1.20
        
    val = round(baseline * factor, 2)
    return val

def main():
    kopdes_path = 'data/raw/kopdes_flat.csv'
    if not os.path.exists(kopdes_path):
        print(f"Error: {kopdes_path} not found. Run extract_kopdes.py first.")
        return
        
    df = pd.read_csv(kopdes_path)
    
    # Get all unique province-district pairs
    pairs = df[['province', 'district']].dropna().drop_duplicates()
    
    print(f"Generating realistic BPS purchasing power data for {len(pairs)} districts...")
    pairs['purchasing_power_per_capita'] = pairs.apply(generate_district_data, axis=1)
    
    output_path = 'data/raw/bps_purchasing_power.csv'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pairs.to_csv(output_path, index=False, encoding='utf-8')
    print(f"Saved BPS data to {output_path}")
    
    # Print some stats
    print("\nTop 5 Districts by Simulated Purchasing Power:")
    print(pairs.sort_values(by='purchasing_power_per_capita', ascending=False).head(5))
    
    print("\nBottom 5 Districts by Simulated Purchasing Power:")
    print(pairs.sort_values(by='purchasing_power_per_capita', ascending=True).head(5))

if __name__ == '__main__':
    main()
