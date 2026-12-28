## **Reconstruction of Long-Term Seasonal Climatologies Using FFT Overview**



This Python script reconstructs a long-term in situ-equivalent seasonal climatology from short-term in situ observations

and satellite-derived sea surface temperatures (SST), supporting Marine Heatwave (MHW) detection in estuarine systems 

with limited observational data and reduced satellite reliability.



##### The method

1. Calculates the Fourier transforms (FFT) of the three input seasonal climatologies.
2. Estimates the phase difference between satellite and in situ climatologies during the overlap period.
3. Estimates an amplitude ratio from the peak-to-peak ranges of the overlapping climatologies.
4. Applies the amplitude and phase correction to the selected Fourier harmonics of the long-term satellite climatology.
5. Applies a mean-bias correction based on the overlapping climatologies.
6. Saves the reconstructed long-term climatology to a CSV file.



##### Input data

The script requires three CSV files:

a. satellite\_long.csv - Long-term satellite-derived seasonal climatology

b. satellite\_short.csv - Satellite-derived seasonal climatology for the overlap period

c. insitu\_short.csv - In situ seasonal climatology for the same overlap period



Each CSV file must contain a header row and a column with the climatological values. 

The example configuration uses SST for the two satellite files and Temperature for the in situ file. 

Change these names to match your own files.



If the CSV files are not in the same folder as the script, provide their full paths or paths relative to the 

folder from which the script is run.



##### 

##### Citation

If you use this code in research, cite the associated method or publication when available. 

Please also acknowledge the use of the code and report any modifications made to the implementation.





##### References



