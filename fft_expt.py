
# play around with FFT

import math
import numpy as np
import matplotlib.pyplot as plt

#from scipy import fftpack


def y1_func(x, a=1, b=1):
    y = a * np.sin(b * 2 * np.pi * x)
    #y[y < 0] = 0
    return y

if __name__ == '__main__':

    b = 1
    spacing = 0.01
    
    x = np.arange(-2, 2 + spacing, spacing)

    #print('Period:', 1/b)
    
    y = y1_func(x, b=b)

    spacing = 0.01
    freqs = np.fft.rfftfreq(y.size, d=spacing)
    print(freqs)
    Y = np.fft.rfft(y)
    Ymag = np.absolute(Y)

    fig, axs = plt.subplots(2, 1, figsize=(20,20))
    
    axs[0].plot(x, y, label='Original')
    axs[0].set_title('Time domain')
    axs[0].set_xlabel('Time')
    axs[0].set_ylabel('y')
    
    axs[1].stem(freqs[1:], Ymag[1:], use_line_collection=True)
    axs[1].set_title('Frequency domain')
    axs[1].set_xlabel('Frequency')
    axs[1].set_ylabel('Y')

    # filtering and reconstruction
    Y2 = Y.copy()
    Y2[freqs > b] = 0
    y2 = np.fft.irfft(Y2, x.size)

    axs[0].plot(x, y2, 'r--', label='Reconstructed')
    axs[0].legend(loc=0, fontsize='small')

    #fig.savefig('fft_expt.png')

    plt.show()
    
    plt.close(fig)

