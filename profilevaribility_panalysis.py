import os, sys
import numpy as np
import matplotlib.pyplot as plt
import profilevaribility_plib as plib

input_data = "public_numpy_data/J1830-1059.folded_aligned_stacked.npy"
mjds_data = "obsinfo_files/J1830-1059.obsinfo.txt"

mjds = np.loadtxt(mjds_data, dtype=str, skiprows=1)[:,1].astype(float)


stack_data = plib.LoadStack(datafile=input_data, stokes='I')

plt.imshow(stack_data, aspect='auto', origin='lower', cmap='afmhot')
plt.show()

mjd_daily, stack_daily = plib.ResampleStack(stack_data, mjds)


difference_map = plib.get_diffmap(stack_daily, subtract='median')


extent_axis = [0,1, np.min(mjd_daily), np.max(mjd_daily)]

plt.imshow(difference_map, aspect='auto', cmap='seismic', vmax=np.max(difference_map), vmin=-np.max(difference_map), origin='lower', extent=extent_axis)
plt.xlabel("Pulse Phase")
plt.ylabel("MJD")
plt.show()
