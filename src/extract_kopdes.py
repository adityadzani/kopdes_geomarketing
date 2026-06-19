import os
import requests
import hashlib
import base64
import json
import pandas as pd
import urllib3
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Config
URL = 'https://api.merahputih.kop.id/api/cooperatives/get-all-nested'
KEY_STR = "Nt4KxPmQzYvHsRwLcBjDuFeGaTiMoXpQ"
IV_STR = "Zd61LpQvMnKtRxYb"
OUTPUT_FILE = 'data/raw/kopdes_flat.csv'

def decrypt_data(encrypted_base64, key_str, iv_str):
    # Setup key and IV
    key = hashlib.sha256(key_str.encode('utf-8')).digest()
    iv = iv_str.encode('utf-8')
    
    # Decode base64 ciphertext
    ciphertext = base64.b64decode(encrypted_base64)
    
    # Decrypt AES-256-CBC
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(ciphertext) + decryptor.finalize()
    
    # Unpad PKCS7
    unpadder = padding.PKCS7(128).unpadder()
    decrypted_bytes = unpadder.update(decrypted_padded) + unpadder.finalize()
    
    return decrypted_bytes.decode('utf-8')

def main():
    print(f"1. Fetching encrypted data from {URL}...")
    try:
        r = requests.get(URL, verify=False, timeout=60)
        r.raise_for_status()
        response_json = r.json()
        encrypted_data = response_json['data']
        print(f"   Successfully fetched {len(encrypted_data)} bytes of encrypted data.")
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

    print("2. Decrypting data...")
    try:
        decrypted_text = decrypt_data(encrypted_data, KEY_STR, IV_STR)
        raw_data = json.loads(decrypted_text)
        print("   Decryption successful.")
    except Exception as e:
        print(f"Error decrypting data: {e}")
        return

    print("3. Flattening nested JSON structure...")
    cooperative_records = []
    
    # The JSON structure:
    # { "total": 83346, "grouped": [ { "province": "...", "count": ..., "districts": [ { "district": "...", "count": ..., "subdistricts": [ { "subdistrict": "...", "count": ..., "cooperatives": [ { "cooperative_id": ..., "name": "...", "latitude": "...", "longitude": "..." } ] } ] } ] } ] }
    grouped = raw_data.get('grouped', [])
    for prov_group in grouped:
        province = prov_group.get('province')
        for dist_group in prov_group.get('districts', []):
            district = dist_group.get('district')
            for sub_group in dist_group.get('subdistricts', []):
                subdistrict = sub_group.get('subdistrict')
                for coop in sub_group.get('cooperatives', []):
                    cooperative_records.append({
                        'cooperative_id': coop.get('cooperative_id'),
                        'name': coop.get('name'),
                        'latitude': coop.get('latitude'),
                        'longitude': coop.get('longitude'),
                        'subdistrict': subdistrict,
                        'district': district,
                        'province': province
                    })

    df = pd.DataFrame(cooperative_records)
    print(f"   Flattened {len(df)} cooperative records.")

    # 4. Check for dummy/invalid coordinates
    print("4. Cleaning and sifting coordinates...")
    # Convert lat/lon to float, handle errors
    df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
    df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
    
    # Define dummy/invalid conditions
    # Dummy Jakarta: lat ≈ -6.2, lon ≈ 106.8
    # 0, 0 coordinates
    is_nan = df['latitude'].isna() | df['longitude'].isna()
    is_zero = (df['latitude'] == 0) & (df['longitude'] == 0)
    is_jakarta_dummy = (df['latitude'].round(2) == -6.20) & (df['longitude'].round(2) == 106.80)
    
    # We mark dummy/invalid coordinates but KEEP them in the database for comprehensive lists
    df['is_dummy_coord'] = is_nan | is_zero | is_jakarta_dummy
    
    # 5. Print statistics
    total_coops = len(df)
    valid_coords = (~df['is_dummy_coord']).sum()
    dummy_coords = df['is_dummy_coord'].sum()
    
    print(f"\n--- Statistics ---")
    print(f"Total Cooperatives Extracted: {total_coops:,}")
    print(f"Cooperatives with Valid Coordinates: {valid_coords:,} ({valid_coords/total_coops*100:.2f}%)")
    print(f"Cooperatives with Dummy/Missing Coordinates: {dummy_coords:,} ({dummy_coords/total_coops*100:.2f}%)")
    
    print("\nTop Provinces by Cooperative Count:")
    print(df['province'].value_counts().head(10))
    
    print("\nTop Provinces by Valid Coordinate Count:")
    print(df[~df['is_dummy_coord']]['province'].value_counts().head(10))

    # Save to file
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    print(f"\nSaved flat CSV file to {OUTPUT_FILE}")

if __name__ == '__main__':
    main()
