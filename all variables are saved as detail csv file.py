#all variables are saved as detail csv file

import os
import csv
from netCDF4 import Dataset

# --- Input NetCDF file path ---
file_path = r"C:\Users\sdeep\OneDrive\Desktop\NetCDF files extraction using py code\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_250KM-2025-07-21-044856-ELE-21.0.nc"

# --- Create output folder inside same path ---
base_folder = os.path.dirname(file_path)
output_folder = os.path.join(base_folder, "Extracted_Variables_CSV")

os.makedirs(output_folder, exist_ok=True)  # create folder if not exists

# --- Open NetCDF ---
nc = Dataset(file_path, mode='r')

print("\nExtracting all variables...")

for var_name, var in nc.variables.items():

    # Build CSV file name
    csv_path = os.path.join(output_folder, f"{var_name}.csv")

    # Extract data safely
    data = var[:]

    # ------------------------------
    # CASE 1: 3-D variables (1, 360, N)
    # ------------------------------
    if data.ndim == 3 and data.shape[0] == 1:
        data = data[0]   # Remove Elevation dimension → shape becomes (360, N)

        with open(csv_path, "w", newline='') as f:
            writer = csv.writer(f)

            # Header: RangeBins
            header = ["Azimuth_Index"] + [f"RangeBin_{i}" for i in range(data.shape[1])]
            writer.writerow(header)

            # Write 360 rows
            for az in range(data.shape[0]):
                writer.writerow([az] + list(data[az]))

    # ------------------------------
    # CASE 2: 2-D variables (1, 360)
    # ------------------------------
    elif data.ndim == 2 and data.shape[0] == 1:
        data = data[0]   # Shape becomes (360,)

        with open(csv_path, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Azimuth_Index", var_name])

            for az in range(data.shape[0]):
                writer.writerow([az, data[az]])

    # ------------------------------
    # CASE 3: 1-D variables (N,)
    # ------------------------------
    elif data.ndim == 1:
        with open(csv_path, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow([var_name])

            for val in data:
                writer.writerow([val])

    # ------------------------------
    # CASE 4: Empty variables (0,)
    # ------------------------------
    elif data.size == 0:
        with open(csv_path, "w", newline='') as f:
            f.write("EMPTY VARIABLE\n")

    # ------------------------------
    # CASE 5: Unsupported dimension size
    # ------------------------------
    else:
        with open(csv_path, "w", newline='') as f:
            f.write(f"Unsupported variable shape: {data.shape}\n")

    print(f"Saved: {csv_path}")

nc.close()

print("\nAll variables extracted successfully!")
print(f"Output folder: {output_folder}")




