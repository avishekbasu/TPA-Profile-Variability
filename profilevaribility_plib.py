import numpy as np
import matplotlib.pyplot as plt

def LoadStack(datafile, stokes='all'):
    """
    This function will load teh stacked data
    and return the numpy array.
    """
    stack_data = np.load(datafile)
    if stokes == 'all':
        pulse_stack = stack_data[:,:,0,:]
    if stokes == 'I':
        pulse_stack = stack_data[:,0,0,:]
    if stokes == 'Q':
        pulse_stack = stack_data[:,1,0,:]
    if stokes == 'U':
        pulse_stack = stack_data[:,2,0,:]
    if stokes == 'V':
        pulse_stack = stack_data[:,3,0,:]
    return pulse_stack



def ResampleStack(stack2d, mjds):
    """
    Resample a pulse stack onto a daily MJD grid using the nearest
    observed profile.
    """

    if stack2d.ndim != 2:
        raise ValueError("stack2d must be a 2D array.")

    if len(mjds) != stack2d.shape[0]:
        raise ValueError("Number of MJDs must equal the number of rows in stack2d.")

    mjd_daily = np.arange(np.ceil(mjds[0]),np.floor(mjds[-1]) + 1,1)

    nearest_idx = np.array([np.argmin(np.abs(mjds - m)) for m in mjd_daily])

    stack_daily = stack2d[nearest_idx]

    return mjd_daily, stack_daily



def get_diffmap(stack2d, subtract='median'):
    """
    This will produce the difference map of the 
    pulse stack. 
    Note it only takes 2d numpy array. 
    If you want to subtract the median profile, choose subtract='median'
    If you want to subtract the mean profile, choose subtract='mean'
    """
    dimension = stack2d.ndim
    if dimension !=2:
        raise ValueError("The array provided do not have satisfy the condition of ndim = 2.")
    else:
        if subtract == 'median':
            subtract_prof = np.median(stack2d, axis=0)
        if subtract == 'mean':
            subtract_prof = np.mean(stack2d, axis=0)

        ones = np.ones(stack2d.shape[0])
        subtract_matrix = np.outer(ones, subtract_prof)
        diffmap = stack2d - subtract_matrix
    return diffmap




