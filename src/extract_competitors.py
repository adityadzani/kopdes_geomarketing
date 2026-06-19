import os
import time
import requests
import pandas as pd

# Overpass API endpoints (we can use multiple to avoid rate limits or failure)
OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter"
]

OUTPUT_FILE = 'data/raw/competitors.csv'
KOPDES_FILE = 'data/raw/kopdes_flat.csv'

def query_overpass(query):
    for url in OVERPASS_URLS:
        try:
            r = requests.post(url, data={'data': query}, timeout=90)
            if r.status_code == 200:
                return r.json()
            elif r.status_code == 429:
                print(f"   Rate limit on {url}, retrying with another server...")
                time.sleep(5)
            else:
                print(f"   Server {url} returned status {r.status_code}, trying next...")
        except Exception as e:
            print(f"   Failed to connect to {url}: {e}, trying next...")
    raise Exception("All Overpass servers failed or timed out.")

def get_competitors_for_province(province_name):
    # Some cleaning of province names for OSM matching
    osm_prov_name = province_name.strip()
    if osm_prov_name == "DKI JAKARTA":
        osm_prov_name = "Daerah Khusus Ibukota Jakarta"
    elif osm_prov_name == "DI YOGYAKARTA":
        osm_prov_name = "Daerah Istimewa Yogyakarta"
    
    # Overpass Query
    query = f"""
    [out:json][timeout:120];
    area["admin_level"="4"]["name"~"{osm_prov_name}",i]->.provArea;
    (
      node["brand"~"Alfamart|Indomaret",i](area.provArea);
      node["name"~"Alfamart|Indomaret",i](area.provArea);
      way["brand"~"Alfamart|Indomaret",i](area.provArea);
      way["name"~"Alfamart|Indomaret",i](area.provArea);
    );
    out center;
    """
    
    data = query_overpass(query)
    elements = data.get('elements', [])
    records = []
    
    for el in elements:
        # Determine coordinate
        lat = el.get('lat')
        lon = el.get('lon')
        if lat is None or lon is None:
            # For ways, Overpass 'out center' puts coordinate in 'center'
            center = el.get('center', {})
            lat = center.get('lat')
            lon = center.get('lon')
            
        if lat is None or lon is None:
            continue
            
        tags = el.get('tags', {})
        name = tags.get('name', '')
        brand = tags.get('brand', '')
        
        # Classify brand
        brand_lower = (brand + " " + name).lower()
        if 'alfamart' in brand_lower:
            resolved_brand = 'Alfamart'
        elif 'indomaret' in brand_lower:
            resolved_brand = 'Indomaret'
        else:
            # Skip if it doesn't clearly match either
            continue
            
        records.append({
            'competitor_id': el.get('id'),
            'name': name or resolved_brand,
            'brand': resolved_brand,
            'latitude': lat,
            'longitude': lon,
            'province': province_name
        })
        
    return records

def main():
    if not os.path.exists(KOPDES_FILE):
        print(f"Error: {KOPDES_FILE} not found. Run extract_kopdes.py first.")
        return
        
    df_kopdes = pd.read_csv(KOPDES_FILE)
    # Get sorted list of unique provinces
    provinces = sorted(df_kopdes['province'].dropna().unique())
    print(f"Found {len(provinces)} provinces in Kopdes dataset.")
    
    all_records = []
    
    for idx, province in enumerate(provinces, 1):
        print(f"[{idx}/{len(provinces)}] Fetching Alfamart/Indomaret for province: {province}...")
        try:
            records = get_competitors_for_province(province)
            all_records.extend(records)
            print(f"   -> Found {len(records)} retail stores.")
            # Sleep slightly to be polite to Overpass API
            time.sleep(2)
        except Exception as e:
            print(f"   -> Error fetching data for {province}: {e}")
            # Continue to next province
            continue
            
    df_comp = pd.DataFrame(all_records)
    
    if len(df_comp) == 0:
        print("Warning: No competitors found. Saving empty DataFrame.")
    else:
        # Drop duplicates based on ID
        df_comp = df_comp.drop_duplicates(subset=['competitor_id'])
        print(f"\nTotal unique competitors extracted: {len(df_comp):,}")
        print(df_comp['brand'].value_counts())
        
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_comp.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    print(f"Saved competitors dataset to {OUTPUT_FILE}")

if __name__ == '__main__':
    main()
