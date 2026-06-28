#!/bin/bash

# ==========================================
# SLURM DIRECTIVES (Job Configuration)
# ==========================================
#SBATCH --job-name=geo_intersection
#SBATCH --partition=cpu-dev
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:30:00
#SBATCH --output=outputs/job_%j.log
#SBATCH --error=outputs/job_%j.err

# ==========================================
# ENVIRONMENT & PATHS CONFIGURATION
# ==========================================
# Get the directory where this bash script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Define the name of the virtual environment folder
VENV_NAME="geo_env_hpc"

# Read the city/value passed as an argument, default to "IBARRA" if empty
VALUE_ARG="${1:-IBARRA}"

echo "[*] Job started at: $(date)"
echo "[*] Processing target value: ${VALUE_ARG}"

# ==========================================
# MODULES & VIRTUAL ENVIRONMENT CHECK
# ==========================================
echo "[*] Loading system modules..."
module purge
module load python
module load gdal

# Check if the virtual environment directory already exists
if [ ! -d "$VENV_NAME" ]; then
    echo "[!] Virtual environment '$VENV_NAME' not found. Creating it now..."
    
    # Create environment
    python -m venv "$VENV_NAME"
    source "$VENV_NAME/bin/activate"
    
    # Upgrade pip and install packages using precompiled binaries
    echo "[*] Installing required libraries..."
    pip install --upgrade pip
    pip install "numpy<2.0" --only-binary=:all:
    pip install geopandas pyogrio fiona shapely --only-binary=:all:
    
    echo "[+] Virtual environment successfully created and configured."
else
    echo "[+] Virtual environment '$VENV_NAME' already exists. Skipping installation."
    source "$VENV_NAME/bin/activate"
fi

# ==========================================
# SCRIPT EXECUTION
# ==========================================
echo "[*] Running geographic intersection script..."

# Execute Python passing the argument directly to sys.argv
python scripts/07_TilesSentinel2HPC.py "$VALUE_ARG"

echo "[+] Job completed successfully at: $(date)"