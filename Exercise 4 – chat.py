
import numpy as np
import matplotlib.pyplot as plt
import argparse

def compute_currents(E, i0_a, E_ref_a, ba, i0_c, E_ref_c, bc):
    """
    Return signed anodic and cathodic current densities at potentials E (array).
    Anodic is positive, cathodic negative.
    Tafel form used: i_a = i0_a * 10^((E - E_ref_a)/ba)
                    i_c = - i0_c * 10^((E_ref_c - E)/bc)
    where ba, bc are in volts per decade.
    """
    i_anodic = i0_a * 10 ** ((E - E_ref_a) / ba)
    i_cathodic = - i0_c * 10 ** ((E_ref_c - E) / bc)
    return i_anodic, i_cathodic

def find_mixed_potential(E, net_current):
    """
    Locate potential where net_current crosses zero using linear interpolation
    between nearest sign-change points. Returns E_mixed or None.
    """
    signs = np.sign(net_current)
    # find indices where sign changes (ignore zeros)
    idxs = np.where(np.sign(net_current[:-1]) != np.sign(net_current[1:]))[0]
    if len(idxs) == 0:
        # try exact zero (unlikely with floats)
        zero_idx = np.where(np.isclose(net_current, 0.0, atol=1e-12))[0]
        if len(zero_idx) > 0:
            return E[zero_idx[0]]
        return None
    i = idxs[0]
    E1, E2 = E[i], E[i+1]
    f1, f2 = net_current[i], net_current[i+1]
    # linear interpolation
    E_mixed = E1 - f1 * (E2 - E1) / (f2 - f1)
    return E_mixed

def plot_evans(E, i_anodic, i_cathodic, E_mixed=None, i_corr=None, units='A/cm^2',
               show_log=True, savepath=None, show_linear=False):
    plt.figure(figsize=(8,6))
    if show_log:
        plt.plot(E, np.log10(np.abs(i_anodic)), label='Anodic (log10 |i_a|)')
        plt.plot(E, np.log10(np.abs(i_cathodic)), label='Cathodic (log10 |i_c|)')
        ylabel = 'log10(current density |{}|)'.format(units)
        if E_mixed is not None and i_corr is not None:
            plt.scatter([E_mixed], [np.log10(i_corr)], marker='o', zorder=5, color='k')
            plt.annotate(f'E_corr = {E_mixed:.3f} V\ni_corr = {i_corr:.3e} {units}',
                         xy=(E_mixed, np.log10(i_corr)),
                         xytext=(E_mixed + 0.05, np.log10(i_corr) + 1.0),
                         arrowprops=dict(arrowstyle='->'),
                         fontsize=9)
    else:
        plt.plot(E, i_anodic, label='Anodic (i_a)')
        plt.plot(E, i_cathodic, label='Cathodic (i_c)')
        ylabel = f'Current density ({units})'
        if E_mixed is not None and i_corr is not None:
            plt.scatter([E_mixed], [i_corr], marker='o', zorder=5, color='k')
            plt.annotate(f'E_corr = {E_mixed:.3f} V\ni_corr = {i_corr:.3e} {units}',
                         xy=(E_mixed, i_corr),
                         xytext=(E_mixed + 0.05, i_corr * 2 if i_corr != 0 else 1e-9),
                         arrowprops=dict(arrowstyle='->'),
                         fontsize=9)

    plt.xlabel('Potential (V vs ref)')
    plt.ylabel(ylabel)
    plt.title('Evans Diagram (Anodic & Cathodic Polarization)')
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend(loc='lower right')
    plt.tight_layout()

    if savepath:
        plt.savefig(savepath, dpi=300)
        print(f"Saved figure to: {savepath}")
    plt.show()


def main():
    parser = argparse.ArgumentParser(description="Plot an Evans diagram (Tafel-type curves).")
    parser.add_argument('--i0a', type=float, default=1e-6, help='anodic exchange current density (A/cm^2)')
    parser.add_argument('--i0c', type=float, default=1e-4, help='cathodic exchange current density (A/cm^2)')
    parser.add_argument('--Eref_a', type=float, default=0.0, help='anodic reference potential (V)')
    parser.add_argument('--Eref_c', type=float, default=0.0, help='cathodic reference potential (V)')
    parser.add_argument('--ba', type=float, default=0.06, help='anodic Tafel slope (V/decade)')
    parser.add_argument('--bc', type=float, default=0.08, help='cathodic Tafel slope (V/decade)')
    parser.add_argument('--emin', type=float, default=-0.6, help='minimum potential (V)')
    parser.add_argument('--emax', type=float, default=0.6, help='maximum potential (V)')
    parser.add_argument('--npts', type=int, default=2000, help='number of potential points')
    parser.add_argument('--units', choices=['A/cm^2','mA/cm^2'], default='A/cm^2', help='display units')
    parser.add_argument('--no-log', dest='show_log', action='store_false', help='plot linear current instead of log')
    parser.add_argument('--save', type=str, default=None, help='filename to save the figure (e.g. evans.png)')
    args = parser.parse_args()

    # potentials
    E = np.linspace(args.emin, args.emax, args.npts)

    # compute currents
    i_anodic, i_cathodic = compute_currents(E, args.i0a, args.Eref_a, args.ba,
                                            args.i0c, args.Eref_c, args.bc)
    net = i_anodic + i_cathodic

    # find mixed potential
    E_mixed = find_mixed_potential(E, net)
    i_corr = None
    if E_mixed is not None:
        # corrosion current (positive magnitude) from anodic branch
        i_corr = args.i0a * 10 ** ((E_mixed - args.Eref_a) / args.ba)
    else:
        print("No mixed potential found in the sampled potential range. Consider expanding Emin/ Emax or adjusting parameters.")

    # convert units if requested
    if args.units == 'mA/cm^2':
        i_anodic *= 1e3
        i_cathodic *= 1e3
        if i_corr is not None:
            i_corr *= 1e3

    # plot
    plot_evans(E, i_anodic, i_cathodic, E_mixed=E_mixed, i_corr=i_corr,
               units=args.units, show_log=args.show_log, savepath=args.save)

    # print numeric results
    if E_mixed is not None and i_corr is not None:
        print(f"Estimated mixed (corrosion) potential: {E_mixed:.6f} V")
        print(f"Estimated corrosion current density: {i_corr:.3e} {args.units}")

if __name__ == '__main__':
    main()
