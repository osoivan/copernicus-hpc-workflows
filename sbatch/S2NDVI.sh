#!/bin/bash
#SBATCH --job-name=sentinel_dndvi
#SBATCH --partition=cpu
#SBATCH --output=logs/dndvi_%A_%a.out
#SBATCH --error=logs/dndvi_%A_%a.err
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=03:00:00

# ==========================================
# 1. ENVIRONMENT SETUP & WORKSPACE COORD
# ==========================================
# Ensure the local log directory exists in HOME
mkdir -p logs

# Detect or define the high-speed scratch storage path
if [ -z "$SCRATCH" ]; then
    USER_NAME=$(whoami)
    SCRATCH_DIR="/scratch/$USER_NAME/sentinel_run"
else
    SCRATCH_DIR="$SCRATCH/sentinel_run"
fi

# Save the current permanent project directory (where you are currently standing)
HOME_PROJECT_DIR=$(pwd)
HOME_OUTPUT_DIR="$HOME_PROJECT_DIR/outputs"

echo "[*] Initializing workspace in fast scratch disk: $SCRATCH_DIR"
mkdir -p "$SCRATCH_DIR/outputs"

# Load the cluster's native software modules
module load python/3.10
module load geospatial/gdal

# Activate your project-specific virtual environment
source geo_env_hpc/bin/activate

# ==========================================
# 2. PARAMETER CAPTURE AND VALIDATION
# ==========================================
START_DATE="${1}"
END_DATE="${2}"
BANDS_ARG="${3:-all}"
MAX_CLOUDS_ARG="${4:-30.0}"

if [ -z "$START_DATE" ] || [ -z "$END_DATE" ]; then
    echo "[-] Error: Missing required date parameters."
    echo "    Usage: sbatch run_extract_scratch.sh <START_DATE> <END_DATE> [BANDS] [MAX_CLOUDS]"
    echo "    Example: sbatch run_extract_scratch.sh 2025-11-01 2025-12-31 B04,B08 40.0"
    exit 1
fi

# ==========================================
# 3. PIPELINE EXECUTION IN $SCRATCH
# ==========================================
echo "[*] Launching Sentinel-2 Pipeline on Compute Node..."
echo "[*] Executing I/O operations directly on high-speed SCRATCH storage..."

# Move to SCRATCH so that output directories are generated there at maximum disk speed
cd "$SCRATCH_DIR"

# Create symbolic links to your original scripts and configuration TXT file
ln -sf "$HOME_PROJECT_DIR/scripts" scripts
ln -sf "$HOME_PROJECT_DIR/outputs/intersected_polygons.txt" outputs/intersected_polygons.txt

# Run the Python extraction and processing script
python scripts/08_ExtractSentinelBands.py \
    --start_date "$START_DATE" \
    --end_date "$END_DATE" \
    --bands "$BANDS_ARG" \
    --max_clouds "$MAX_CLOUDS_ARG"

# ==========================================
# 4. DATA MIGRATION TO HOME & CLEANUP
# ==========================================
echo "[*] Processing completed successfully in Scratch."
echo "[*] Copying only the refined final products back to your permanent $HOME..."

# Ensure the permanent outputs directory exists and copy the generated tifs, csv, and plots
mkdir -p "$HOME_OUTPUT_DIR"
cp -r outputs/* "$HOME_OUTPUT_DIR/"

# Return to your original directory and purge the temporary scratch workspace
cd "$HOME_PROJECT_DIR"
rm -rf "$SCRATCH_DIR"

echo "[+] SLURM Job completed via optimal architecture."
echo "[+] All refined files are safely stored in: $HOME_OUTPUT_DIR"