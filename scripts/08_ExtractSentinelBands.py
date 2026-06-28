import os
import sys
import zipfile
import argparse
from pathlib import Path
from datetime import datetime
import numpy as np
import rasterio
from rasterio.enums import Resampling
import matplotlib.pyplot as plt
import pandas as pd

def extract_and_calculate_ndvi_with_cloud_mask():
    parser = argparse.ArgumentParser(description="Extract Sentinel-2 10m bands with SCL cloud filtering, compute masked NDVI, and generate stats using a dynamic Tile TXT input.")
    parser.add_argument("--start_date", type=str, required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end_date", type=str, required=True, help="End date (YYYY-MM-DD)")
    parser.add_argument("--bands", type=str, default="all", help="Comma-separated 10m bands (B02,B03,B04,B08) or 'all'")
    parser.add_argument("--max_clouds", type=float, default=30.0, help="Maximum allowed cloud percentage (0-100)")
    
    args = parser.parse_args()
    
    # 1. Validate input dates
    try:
        start_dt = datetime.strptime(args.start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(args.end_date, "%Y-%m-%d")
    except ValueError:
        print("[-] Error: Date format must be YYYY-MM-DD.")
        sys.exit(1)

    # Base project paths (Adjust based on Local or HPC environment)
    SENTINEL_DB = Path("/sw/db/sentinel")
    # SENTINEL_DB = Path(r"D:\Google Drive Esintegeo\CesarIvan\MASTER PROGRAMS\Courses\HPCGEECopernicus\data\images")
    
    # 2. Dynamically read the intersected_polygons.txt file
    txt_path = Path("outputs") / "intersected_polygons.txt"
    if not txt_path.exists():
        print(f"[-] Error: Configuration file not found at {txt_path}")
        sys.exit(1)
        
    with open(txt_path, "r") as f:
        tile_code = f.read().strip()
        
    if not tile_code:
        print(f"[-] Error: The file {txt_path} is empty.")
        sys.exit(1)
        
    print(f"[+] Tile successfully detected from TXT file: {tile_code}")

    # 3. Define the default output folder using the TILE and the temporal range
    folder_output_name = f"{tile_code}_{args.start_date}_to_{args.end_date}"
    OUTPUT_BASE = Path("outputs") / folder_output_name
    OUTPUT_BASE.mkdir(parents=True, exist_ok=True)
    print(f"[+] All processing outputs will be saved by default in: {OUTPUT_BASE}")
    
    # Strictly define the 10-meter native resolution band ecosystem
    NATIVE_10M_BANDS = ["B02", "B03", "B04", "B08"]
    
    # Parse the bands parameter
    user_requested_scl = False
    if args.bands.lower() == "all":
        user_bands = NATIVE_10M_BANDS.copy()
    else:
        user_bands = []
        for b in args.bands.split(","):
            b_clean = b.strip().upper()
            if len(b_clean) == 2 and b_clean.startswith("B") and b_clean[1].isdigit():
                b_clean = f"B0{b_clean[1]}"
            
            if b_clean == "SCL":
                user_requested_scl = True
            elif b_clean in NATIVE_10M_BANDS:
                user_bands.append(b_clean)
            else:
                print(f"[-] Warning: Band {b_clean} omitted. This script focuses on 10m bands: {NATIVE_10M_BANDS}")

        if not user_bands and not user_requested_scl:
            print("[-] Error: No valid 10m bands were selected.")
            sys.exit(1)

    # Internal extraction list to ensure critical NDVI bands are processed in the background
    extraction_targets = list(set(user_bands + ["B04", "B08"]))
    
    if not SENTINEL_DB.exists():
        print(f"[-] Error: Central repository path {SENTINEL_DB} does not exist.")
        sys.exit(1)

    print(f"[*] Scanning files in {SENTINEL_DB}...")
    all_zips = list(SENTINEL_DB.glob("*.SAFE.zip"))
    valid_zips = []
    
    for zip_path in all_zips:
        try:
            # Filter by date and ensure the filename contains the TILE identifier (e.g., _T17MQS_)
            # The Sentinel-2 naming standard includes the tile ID with a prefixed 'T'
            if f"_T{tile_code}_" in zip_path.name or f"_{tile_code}_" in zip_path.name:
                parts = zip_path.name.split("_")
                date_str = parts[2].split("T")[0] 
                file_dt = datetime.strptime(date_str, "%Y%m%d")
                if start_dt <= file_dt <= end_dt:
                    valid_zips.append((zip_path, file_dt))
        except (IndexError, ValueError):
            continue

    if not valid_zips:
        print(f"[-] No images found for Tile {tile_code} between {args.start_date} and {args.end_date}.")
        sys.exit(0)
        
    valid_zips.sort(key=lambda x: x[1])
    print(f"[+] Found {len(valid_zips)} valid images for Tile {tile_code}. Evaluating cloud cover...")

    ndvi_records = []

    for zip_path, file_dt in valid_zips:
        display_date = file_dt.strftime('%Y-%m-%d')
        folder_name = zip_path.name.replace(".zip", "")
        
        # Individual folders for each scene are created inside the new structured dynamic path
        current_output_dir = OUTPUT_BASE / folder_name
        current_output_dir.mkdir(parents=True, exist_ok=True)
        
        # --- PHASE 1: Quick SCL band extraction to calculate cloud cover ---
        scl_filename = None
        with zipfile.ZipFile(zip_path, 'r') as z:
            scl_info = [f for f in z.infolist() if "_SCL_" in f.filename and f.filename.endswith(".jp2")]
            if scl_info:
                file_info = scl_info[0]
                base_filename = os.path.basename(file_info.filename)
                scl_filename = current_output_dir / base_filename
                with z.open(file_info) as source, open(scl_filename, "wb") as target:
                    target.write(source.read())

        if not scl_filename or not scl_filename.exists():
            print(f"[-] Warning: SCL band not found for {display_date}. Skipping scene.")
            continue

        # Calculate cloud percentage using SCL matrix values
        with rasterio.open(scl_filename) as scl_src:
            scl_data = scl_src.read(1)
            total_valid_pixels = np.count_nonzero(scl_data != 0)
            cloud_pixels = np.isin(scl_data, [3, 8, 9, 10]).sum()
            cloud_percentage = (cloud_pixels / total_valid_pixels) * 100.0

        print(f"\n[*] Scene: {zip_path.name} ({display_date}) -> Calculated Clouds: {cloud_percentage:.2f}%")

        if cloud_percentage > args.max_clouds:
            print(f"   [!] Skipped: Cloud cover exceeds the limit of {args.max_clouds}%.")
            for f in current_output_dir.glob("*"):
                f.unlink()
            current_output_dir.rmdir()
            continue

        print(f"   [+] Approved: Extracting native 10m bands...")

        # --- PHASE 2: Extracting the required 10m bands ---
        with zipfile.ZipFile(zip_path, 'r') as z:
            for file_info in z.infolist():
                filename = file_info.filename
                if not filename.endswith(".jp2") or "_SCL_" in filename:
                    continue
                
                base_filename = os.path.basename(filename)
                should_extract = False
                
                for band in extraction_targets:
                    if f"_{band}_" in base_filename or base_filename.endswith(f"_{band}.jp2") or f"_{band}_" in filename:
                        # Ensure native 10m resolution architecture is isolated
                        if "_10m" in filename or "_10m" in base_filename or not any(x in filename for x in ["_20m", "_60m"]):
                            should_extract = True
                            break
                
                if should_extract:
                    target_file_path = current_output_dir / base_filename
                    with z.open(file_info) as source, open(target_file_path, "wb") as target:
                        target.write(source.read())

        # --- PHASE 3: Cloud-Masked NDVI Calculation ---
        b04_path = list(current_output_dir.glob("*_B04_10m*.jp2")) or list(current_output_dir.glob("*_B04*.jp2"))
        b08_path = list(current_output_dir.glob("*_B08_10m*.jp2")) or list(current_output_dir.glob("*_B08*.jp2"))
        
        if b04_path and b08_path:
            try:
                with rasterio.open(b04_path[0]) as red_src, rasterio.open(b08_path[0]) as nir_src, rasterio.open(scl_filename) as scl_src:
                    red = red_src.read(1).astype('float32')
                    nir = nir_src.read(1).astype('float32')
                    
                    # Resample SCL from 20m to 10m to match grid dimensions
                    scl_resampled = scl_src.read(
                        1,
                        out_shape=(red_src.height, red_src.width),
                        resampling=Resampling.nearest
                    )
                    
                    meta = red_src.meta.copy()
                    meta.update(dtype=rasterio.float32, count=1, driver='GTiff')
                    
                    with np.errstate(divide='ignore', invalid='ignore'):
                        ndvi = (nir - red) / (nir + red)
                    
                    cloud_mask = np.isin(scl_resampled, [3, 8, 9, 10])
                    ndvi[cloud_mask] = np.nan
                    ndvi[(ndvi < -1.0) | (ndvi > 1.0)] = np.nan
                    
                    mean_ndvi = float(np.nanmean(ndvi))
                    std_ndvi = float(np.nanstd(ndvi))
                    
                    print(f"   [+] Cloud-Free Mean NDVI: {mean_ndvi:.4f} (±{std_ndvi:.4f})")
                    
                    ndvi_records.append({
                        "Date": display_date,
                        "Image_Name": zip_path.name,
                        "Cloud_Cover_Pct": cloud_percentage,
                        "Mean_NDVI": mean_ndvi,
                        "Std_NDVI": std_ndvi
                    })
                    
                    ndvi_output_path = current_output_dir / f"{folder_name}_NDVI_masked_10m.tif"
                    with rasterio.open(ndvi_output_path, 'w', **meta) as dst:
                        dst.write(ndvi, 1)
                        
            except Exception as e:
                print(f"   [-] Error calculating NDVI: {e}")
        else:
            print("   [-] Warning: Missing 10m Red (B04) or NIR (B08) bands. NDVI calculation skipped.")

        # --- PHASE 3B: Internal Storage Cleanup ---
        for band in ["B04", "B08"]:
            if band not in user_bands:
                for temp_file in current_output_dir.glob(f"*{band}*.jp2"):
                    temp_file.unlink()
                    
        if not user_requested_scl and scl_filename.exists():
            scl_filename.unlink()

    # --- PHASE 4: Export Statistical Reports and Temporal Plot ---
    if ndvi_records:
        # Save the NDVI folder directly inside the dynamic path structured by the Tile code
        ndvi_out_dir = OUTPUT_BASE / "NDVI"
        ndvi_out_dir.mkdir(parents=True, exist_ok=True)
        
        df = pd.DataFrame(ndvi_records)
        table_path = ndvi_out_dir / "ndvi_time_series_report.csv"
        df.to_csv(table_path, index=False)
        print(f"\n[+] Statistical report generated at: {table_path}")
        print(df.to_string(index=False))
        
        plt.figure(figsize=(11, 5))
        plt.plot(df["Date"], df["Mean_NDVI"], marker='o', color='darkgreen', linestyle='-', linewidth=2, label="Mean NDVI (10m)")
        plt.fill_between(df["Date"], df["Mean_NDVI"] - df["Std_NDVI"], df["Mean_NDVI"] + df["Std_NDVI"], color='darkgreen', alpha=0.15, label="Standard Deviation")
        
        plt.title(f"Cleaned NDVI Temporal Trend - Tile {tile_code} (10m Native Resolution)", fontsize=12, fontweight='bold')
        plt.xlabel("Acquisition Date", fontsize=11)
        plt.ylabel("NDVI Value", fontsize=11)
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.ylim(-0.1, 1.0)
        plt.xticks(rotation=45)
        plt.legend(loc="upper left")
        plt.tight_layout()
        
        plot_path = ndvi_out_dir / "ndvi_temporal_plot.png"
        plt.savefig(plot_path, dpi=300)
        plt.close()
        print(f"[+] Statistical plot generated at: {plot_path}")

if __name__ == "__main__":
    extract_and_calculate_ndvi_with_cloud_mask()