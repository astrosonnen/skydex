import numpy as np
from astropy.cosmology import FlatLambdaCDM
from astropy import units as u, constants as const
import pylab
from matplotlib.ticker import MultipleLocator
from matplotlib import rc
rc('text', usetex=True)


theta_2 = -0.5 # position of Image 2 relative to the lens centre
theta_1s = [0.6, 0.7, 0.8] # positions of Image 1 (trying a few)
nt1 = len(theta_1s)

zd = 0.7 # lens photo-z
zs = 1.5 # arbitrary source spec-z

cosmo_h70 = FlatLambdaCDM(H0=70., Om0=0.3)

dd = cosmo_h70.angular_diameter_distance(zd)
ds = cosmo_h70.angular_diameter_distance(zs)
dds = cosmo_h70.angular_diameter_distance(zd, zs)
s_cr = const.c**2/(4.*np.pi*const.G)*ds/dds/dd
arcsec2kpc = (np.deg2rad(1./3600.) * dd).to_value(u.kpc)

ddt = (1.+zd) * dd*ds/dds # time-delay distance

# the lens model is a circular power-law profile
# letting the density slope vary between 1.5 and 2.5

ngamma = 11
gamma_grid = np.linspace(1.5, 2.5, ngamma)

# defines lensing-related functions
def alpha(t, tein, gamma):
    return tein * t/abs(t) * (abs(t)/tein)**(2.-gamma)

def kappa(t, tein, gamma): 
    # dimensionless surface mass density
    return (3.-gamma)/2. * (abs(t)/tein)**(1.-gamma)

def mu_r(t, tein, gamma):
    # radial magnification
    return (1. + alpha(t, tein, gamma)/t - 2.*kappa(t, tein, gamma))**(-1)

def mu_t(t, tein, gamma):
    # tangential magnification
    return (1. - alpha(t, tein, gamma)/t)**(-1)

def mu(t, tein, gamma):
    return mu_r(t, tein, gamma) * mu_t(t, tein, gamma)

def lenspot(t, tein, gamma):
    return 1./(3.-gamma) * tein**2 * (abs(t)/tein)**(3.-gamma)

def timedelay(t, tein, gamma):
    return 0.5*alpha(t, tein, gamma)**2 - lenspot(t, tein, gamma)

colseq = pylab.rcParams['axes.prop_cycle'].by_key()['color']

fsize = 18

fig, ax = pylab.subplots(2, 1, figsize=(8, 8))
pylab.subplots_adjust(left=0.09, right=0.99, bottom=0.08, top=1., hspace=0.)

for i in range(nt1):
    # looping over the positions of image 1

    tein_grid = np.zeros(ngamma)
    r_mu_grid = np.zeros(ngamma)
    dt_grid = np.zeros(ngamma)

    for n in range(ngamma):
        # looping over the power-law slope grid 
        # solves for the Einstein radius
        tein = ((theta_1s[i] - theta_2)/(theta_1s[i]**(2.-gamma_grid[n]) + (-theta_2)**(2. - gamma_grid[n])))**(1./(gamma_grid[n] - 1.))
        tein_grid[n] = tein

        r_mu_grid[n] = abs(mu(theta_1s[i], tein, gamma_grid[n]) / mu(theta_2, tein, gamma_grid[n]))

        dt = ddt/const.c * np.deg2rad(1./3600.)**2 * (timedelay(theta_2, tein, gamma_grid[n]) - timedelay(theta_1s[i], tein, gamma_grid[n]))
        dt_grid[n] = dt.to_value(u.day)

    ax[0].plot(gamma_grid, r_mu_grid, color=colseq[i], label="$\\theta_1=%2.1f''$"%theta_1s[i])
    ax[1].plot(gamma_grid, dt_grid, color=colseq[i])

ax[0].tick_params(which='both', axis='both', direction='in', labelsize=fsize, labelbottom=False, right=True, top=True)
ax[1].tick_params(which='both', axis='both', direction='in', labelsize=fsize, right=True, top=True)

ax[0].set_xlim(gamma_grid[0], gamma_grid[-1])
ax[1].set_xlim(gamma_grid[0], gamma_grid[-1])

ax[0].xaxis.set_major_locator(MultipleLocator(0.2))
ax[0].xaxis.set_minor_locator(MultipleLocator(0.05))
ax[1].xaxis.set_major_locator(MultipleLocator(0.2))
ax[1].xaxis.set_minor_locator(MultipleLocator(0.05))

ax[0].yaxis.set_major_locator(MultipleLocator(0.5))
ax[0].yaxis.set_minor_locator(MultipleLocator(0.1))

ax[1].yaxis.set_major_locator(MultipleLocator(10))
ax[1].yaxis.set_minor_locator(MultipleLocator(2))

ax[0].legend(loc='upper left', fontsize=fsize)
ax[0].set_ylabel('$|\mu_{1}/\mu_{2}|$', fontsize=fsize)

ax[1].set_xlabel('Density slope $\gamma$', fontsize=fsize)
ax[1].set_ylabel('Time delay (days)', fontsize=fsize)

ax[1].text(1.6, 40., '$z_{\mathrm{s}}=%3.2f$'%zs, fontsize=fsize)

pylab.savefig('circular_powerlaw.png')
pylab.show()

