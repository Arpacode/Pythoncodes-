@njit(parallel=True, cache=True)

#my function
def sumsquaressafe(x):
    n = x.size
    partial = np.zeros(numba.get_num_threads())

#first loop 
    for i in prange(n):
        tid = numba.get_thread_id()
        xi = x[i]
        partial[tid] += xi * xi 
    total = 0.0
    
   #second loop 
    
    for t in range(partial.size):
        total += partial[t]
        
        #declearing the total 
    return total