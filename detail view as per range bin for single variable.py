#detail view as per range bin for single variable

import os
import csv
from netCDF4 import Dataset

# --- Your NetCDF file path ---
file_path = r"C:\Users\sdeep\OneDrive\Desktop\NetCDF files extraction using py code\DWRIGCAR-Level1A-IGCAR_OPERATIONAL-26-IGCAR_OPERATIONAL_250KM-2025-07-21-044856-ELE-21.0.nc"

# Output file path (same directory)
folder = os.path.dirname(file_path)
csv_file = os.path.join(folder, "TxPower_Horizontal_data.csv")

# Variable to extract
target_variable = "TxPower_Horizontal"

# Open NetCDF file
nc = Dataset(file_path, mode='r')

# Check if variable exists
if target_variable not in nc.variables:
    print(f"Variable '{target_variable}' not found!")
    nc.close()
    exit()

# Read data
var_data = nc.variables[target_variable][:]   # shape = (1, 360, 632)

# Remove the elevation dimension (0)
var_data = var_data[0]   # now shape = (360, 632)

# Write to CSV
with open(csv_file, "w", newline='') as f:
    writer = csv.writer(f)

    # Write header: Range Bin numbers (0 to 631)
    header = ["Azimuth_Index"] + [f"RangeBin_{i}" for i in range(var_data.shape[1])]
    writer.writerow(header)

    # Write each azimuth row
    for az in range(var_data.shape[0]):
        writer.writerow([az] + list(var_data[az]))

nc.close()

print(f"CSV created successfully at:\n{csv_file}")

