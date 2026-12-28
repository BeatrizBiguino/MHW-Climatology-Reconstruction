import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.fftpack import fft, ifft


# USER INPUT - DATA FILES AND SETTINGS

# File paths
file_sat_long = "satellite_long.csv"
file_sat_short = "satellite_short.csv"
file_insitu_short = "insitu_short.csv"

# Column names containing the seasonal climatologies
column_sat_long = "SST"
column_sat_short = "SST"
column_insitu_short = "SST"

# Number of Fourier harmonics to correct (1 = annual cycle)
n_harmonics = 1

# Output file
output_file = "reconstructed_insitu_climatology.csv"




# METHOD - DO NOT MODIFY

# 1. Load data
clim_sat_long = pd.read_csv(file_sat_long)[column_sat_long].to_numpy(dtype=float)
clim_sat_short = pd.read_csv(file_sat_short)[column_sat_short].to_numpy(dtype=float)
clim_in_situ_short = pd.read_csv(file_insitu_short)[column_insitu_short].to_numpy(dtype=float)


# 2. Compute FFTs for the datasets
fft_sat_short  = fft(clim_sat_short)
fft_insitu_short = fft(clim_in_situ_short)
fft_sat_long = fft(clim_sat_long)


# 3. Fourier amplitude and phase correction
amp_sat = np.abs(fft_sat_short)

transfer_function = np.ones_like(fft_sat_short, dtype=complex)

for k in range(1, n_harmonics + 1):

    if amp_sat[k] > 0:

        # Phase difference
        phase_diff = (
            np.angle(fft_insitu_short[k]) -
            np.angle(fft_sat_short[k])
        )

        # Amplitude ratio
        amp_ratio = (
            np.ptp(clim_in_situ_short) /
            np.ptp(clim_sat_short)
        )

        # Amplitude + phase transfer function
        H = amp_ratio * np.exp(1j * phase_diff)

        transfer_function[k] = H
        transfer_function[-k] = np.conj(H)


# Apply amplitude + phase correction
fft_insitu_long = fft_sat_long * transfer_function

# Back to time domain
# clim_insitu_long = climatology (mean seasonal cycle) of the reconstructed “in situ” long-term time series
clim_insitu_long = np.real(ifft(fft_insitu_long))


# 4. Bias correction
mean_sat_overlap = np.mean(clim_sat_short)

mean_insitu_overlap = np.mean(clim_in_situ_short)

bias_correction = (mean_insitu_overlap - mean_sat_overlap)

# Apply bias without changing amplitude or phase
clim_insitu_long = (clim_insitu_long + bias_correction)


# 5. Save results
pd.DataFrame({"Reconstructed_insitu_climatology": clim_insitu_long}).to_csv(output_file, index=False)

print("Reconstruction completed successfully!")
print(f"Output saved to: {output_file}")
