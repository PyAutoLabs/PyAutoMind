"""Blank-sky scatter of n x n block means over what the noise map predicts for independent pixels. A noise map which allows for drizzling's correlation tends to 1 as n grows; one which is too large stays below 1."""
import numpy as np, glob, sys; from astropy.io import fits; from scipy.ndimage import median_filter, binary_dilation
import os; R = os.path.join(os.environ['WORKSPACE'], 'dataset/imaging/')
for n_ in ('cosmos_web_ring', *(f'cosmos_web_ring/wavebands/{b}' for b in ('F115W', 'F150W', 'F277W', 'F444W')), 'slacs1430+4105', 'slacs1430+4105_hst/f814w'):
    D = fits.getdata(R + n_ + '/data.fits').astype(float); N = fits.getdata(R + n_ + '/noise_map.fits').astype(float); ny, nx = D.shape; y, x = np.mgrid[:ny, :nx]; ok = np.hypot(y - ny / 2, x - nx / 2) > .42 * min(ny, nx)
    z = D - median_filter(D, 31); s = np.std(z[ok]); 
    for _ in range(6): s = 1.4826 * np.median(np.abs(z[ok])); ok &= np.abs(z) < 4 * s
    big = median_filter(D, 5); ok &= ~binary_dilation(np.abs(big - np.median(big[ok])) > 3 * s, iterations=2); z = D - np.median(D[ok]); out = []
    for n in (1, 2, 3, 4, 6, 8):
        H = ny // n, nx // n; c = lambda a: a[:H[0] * n, :H[1] * n].reshape(H[0], n, H[1], n); full = c(ok).all((1, 3)); m = c(z).mean((1, 3)); p = np.sqrt(c(N ** 2).sum((1, 3))) / n ** 2
        loc = m - median_filter(np.where(full, m, np.median(m[full])), max(3, 32 // n | 1)) if n < 6 else m - np.median(m[full]); q = (loc / p)[full]; out.append((n, round(1.4826 * float(np.median(np.abs(q - np.median(q)))), 2), int(full.sum())))
    print(n_, 'floor %.4f, share of pixels at it %.2f' % (N.min(), np.mean(N <= N.min() * 1.0001)), '| block side: scatter / predicted (blocks)', ' '.join('%d: %.2f (%d)' % o for o in out))
