from pathlib import Path
import zipfile
import geopandas as gpd
import fiona

# ==========================================
# PATH CONFIGURATION & FILTERS
# ==========================================
try:
    # Works when running as a standard .py script (HPC / Terminal)
    PROJECT_DIR = Path(__file__).resolve().parents[1]
    print(f"[*] Running as script. Project root: {PROJECT_DIR}")
except NameError:
    # Triggers automatically inside a Jupyter Notebook
    PROJECT_DIR = Path.cwd().parent
    print(f"[*] Running in Jupyter. Project root: {PROJECT_DIR}")

# Project directories
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_DIR = PROJECT_DIR / "outputs"

# Exact file paths
SHAPEFILE_PATH = DATA_DIR / "shapefiles" / "zona_urbana_a" / "zona_urbana.shp"
ZIP_KML_PATH = DATA_DIR / "S2A_OPER_GIP_TILPAR_MPC__20151209T095117_V20150622T000000_21000101T000000_B00.zip"
OUTPUT_TXT_PATH = OUTPUT_DIR / "intersected_polygons.txt"

# --- Shapefile attribute filter ---
ATTRIBUTE = "nam"
user_input = input("[?] Enter the VALUE for the attribute filter (Press Enter for 'IBARRA'): ").strip()
VALUE = user_input if user_input else "IBARRA"

# Column in the KML identifying the polygons (e.g., 'Name', 'id')
KML_ID_COLUMN = "Name" 

# ==========================================
# PROCESSING FUNCTIONS
# ==========================================

def load_kml_from_zip(zip_path):
    """Reads a KML file directly from a ZIP archive without extracting it to disk."""
    print(f"[*] Reading ZIP file: {zip_path}")
    
    with zipfile.ZipFile(zip_path, 'r') as z:
        kml_files = [f for f in z.namelist() if f.endswith('.kml')]
        if not kml_files:
            raise FileNotFoundError("No .kml file found inside the ZIP archive.")
        kml_name = kml_files[0]
    
    # Enable KML driver directly via fiona to avoid Geopandas internal deprecations
    if 'KML' not in fiona.supported_drivers:
        fiona.supported_drivers['KML'] = 'rw'
    
    # Use Fiona's Virtual File System (vfs) to read directly from memory
    uri = f"zip://{zip_path}!{kml_name}"
    
    # Force engine='fiona' to handle the virtual path correctly
    gdf_kml = gpd.read_file(uri, driver='KML', engine='fiona')
    return gdf_kml

def main():
    # Ensure the output directory exists before writing results
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Safety check for input files
    if not SHAPEFILE_PATH.exists() or not ZIP_KML_PATH.exists():
        print("[-] Error: Verify that paths match your project structure.")
        print(f"Expected Shapefile: {SHAPEFILE_PATH}")
        print(f"Expected ZIP file: {ZIP_KML_PATH}")
        return

    print("[*] Loading Shapefile...")
    gdf_shape = gpd.read_file(SHAPEFILE_PATH)

    # --- Apply attribute filter ---
    print(f"[*] Filtering Shapefile where {ATTRIBUTE} == '{VALUE}'...")
    if ATTRIBUTE in gdf_shape.columns:
        gdf_shape = gdf_shape[gdf_shape[ATTRIBUTE] == VALUE]
        
        # Check if the filter returned any features
        if gdf_shape.empty:
            print(f"[-] Error: No records found matching {ATTRIBUTE} == '{VALUE}'. Check your data.")
            return
        print(f"[+] Filter applied successfully. Remaining features: {len(gdf_shape)}")
    else:
        print(f"[-] Error: Attribute column '{ATTRIBUTE}' not found in Shapefile. Available columns: {list(gdf_shape.columns)}")
        return

    print("[*] Loading KML from ZIP...")
    gdf_kml = load_kml_from_zip(ZIP_KML_PATH)

    # 1. Match Coordinate Reference Systems (CRS)
    if gdf_shape.crs != gdf_kml.crs:
        print(f"[*] Reprojecting Shapefile from {gdf_shape.crs} to {gdf_kml.crs}...")
        gdf_shape = gdf_shape.to_crs(gdf_kml.crs)

    print("[*] Calculating intersections...")
    # 2. Spatial Join (Spatial intersection)
    intersection = gpd.sjoin(gdf_kml, gdf_shape, how="inner", predicate="intersects")

    # 3. Extract unique polygon identifiers from the KML
    if KML_ID_COLUMN in intersection.columns:
        intersected_polygons = intersection[KML_ID_COLUMN].dropna().unique().tolist()
    else:
        print(f"[!] Warning: Column '{KML_ID_COLUMN}' not found. Available columns: {list(intersection.columns)}")
        alt_col = 'Name' if 'Name' in intersection.columns else intersection.columns[0]
        intersected_polygons = intersection[alt_col].dropna().unique().tolist()

    # 4. Save clean results to the output TXT file (No headers, one per line)
    print(f"[*] Saving clean results to: {OUTPUT_TXT_PATH}")
    with open(OUTPUT_TXT_PATH, "w", encoding="utf-8") as f:
        for poly in sorted(intersected_polygons):
            f.write(f"{poly}\n")

    print("[+] Process completed successfully!\n")
    
    # 5. Print the content of the generated TXT file to the console
    print("=" * 40)
    print(" OUTPUT TXT CONTENT:")
    print("=" * 40)
    if intersected_polygons:
        with open(OUTPUT_TXT_PATH, "r", encoding="utf-8") as f:
            print(f.read().strip())
    else:
        print("[No intersecting polygons found]")
    print("=" * 40)

if __name__ == "__main__":
    main()