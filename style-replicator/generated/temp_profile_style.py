# === STYLE TEMPLATE: temp_profile ===
# Reference:  temperature_profile_4panel.png
# Generated:  2026-04-25  iter1
# Skill:      [STYLE-SKILL ACTIVE]
# Usage:      python temp_profile_style.py
#             from temp_profile_style import plot_template
#
# Plot type:  Atmospheric vertical profile
#             X = temperature (linear), Y = pressure (log, inverted top-to-bottom)
#             4 line series, no legend, no markers
#             Grid on (major + minor), all spines visible

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


STYLE = {
    # Figure geometry
    'fig_width':        6.0,      # inches (portrait aspect)
    'fig_height':       7.0,      # inches
    'fig_facecolor':    'white',
    'axes_facecolor':   'white',

    # Layout
    'wspace':           0.0,      # single panel, not used
    'hspace':           0.0,

    # Spines — all four visible (standard box frame)
    'spine_top':        True,
    'spine_right':      True,
    'spine_linewidth':  0.8,

    # Ticks
    'tick_direction':   'out',
    'tick_length_major': 4.0,
    'tick_width':        0.8,
    'minor_ticks':       True,    # minor ticks visible on log y-axis
    'tick_labelsize':    11,

    # Axis scales and orientation
    'xscale':           'linear',
    'yscale':           'log',
    'yaxis_inverted':   True,     # pressure axis: low pressure at top, high at bottom

    # Axis limits (approximate from reference)
    'xlim':             [170, 295],
    'ylim':             [1050, 8e-3],   # [surface, TOA] — inverted range for log

    # Typography
    'font_family':      'sans-serif',
    'label_fontsize':   12,
    'title_fontsize':   14,
    'legend_fontsize':  10,
    'tick_labelsize':   11,

    # Lines — no markers
    'linewidth':        1.8,
    'linestyle':        '-',
    'marker':           None,
    'markersize':       0,

    # Color cycle: standard matplotlib default (C0–C3)
    'colors': [
        '#1f77b4',   # C0 blue
        '#ff7f0e',   # C1 orange
        '#2ca02c',   # C2 green
        '#d62728',   # C3 red
    ],

    # Grid — enabled, both major and minor, light gray
    'grid':             True,
    'grid_which':       'both',   # 'major', 'minor', or 'both'
    'grid_color':       '#cccccc',
    'grid_alpha':       0.7,
    'grid_linestyle':   '-',
    'grid_linewidth':   0.5,

    # Legend — absent in reference
    'legend_frameon':   False,
    'legend_framealpha': 0.8,
    'legend_loc':       'best',
    'legend_ncol':      1,
}


def plot_template(data_dict=None, style_override=None):
    """
    Atmospheric vertical temperature profile — style template.

    Parameters
    ----------
    data_dict : dict or None
        Follows the shared contract (see below). If None, demo_data is used.
        data_dict contract:
            {
              'panel_0': {
                'series': {
                  'label_string': {
                    'x': np.array([...]),   # temperature values (K), shape (N,)
                    'y': np.array([...]),   # pressure values (hPa), shape (N,)
                  }, ...
                },
                'meta': {
                  'xlabel': 'Temperature (K)',
                  'ylabel': 'Pressure (hPa)',
                  'title':  'Temperature',
                  'xscale': 'linear',
                  'yscale': 'log',
                  'xlim':   [170, 295],
                  'ylim':   [1050, 8e-3],
                },
              },
            }
        NOTE: For pressure profiles, x=temperature and y=pressure.
        The y-axis is logarithmic and inverted (surface at bottom, TOA at top).

    style_override : dict or None
        Any keys present will update STYLE before plotting.

    Returns
    -------
    fig, axes : tuple
        Matplotlib figure and list of axes.
    """
    if data_dict is None:
        data_dict = demo_data

    S = dict(STYLE)
    if style_override:
        S.update(style_override)

    # --- rcParams (scoped inside function to avoid polluting caller) ---
    plt.rcParams.update({
        'font.family':      S['font_family'],
        'axes.linewidth':   S['spine_linewidth'],
        'xtick.direction':  S['tick_direction'],
        'ytick.direction':  S['tick_direction'],
        'xtick.major.size': S['tick_length_major'],
        'ytick.major.size': S['tick_length_major'],
        'xtick.major.width': S['tick_width'],
        'ytick.major.width': S['tick_width'],
        'xtick.labelsize':  S['tick_labelsize'],
        'ytick.labelsize':  S['tick_labelsize'],
    })

    # --- Figure and axes ---
    fig, ax = plt.subplots(
        1, 1,
        figsize=(S['fig_width'], S['fig_height']),
        facecolor=S['fig_facecolor'],
    )
    axes = [ax]

    ax.set_facecolor(S['axes_facecolor'])

    # All four spines visible
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_linewidth(S['spine_linewidth'])

    # Minor ticks — important on log axis
    if S['minor_ticks']:
        ax.minorticks_on()

    # Grid — applied to both major and minor
    if S['grid']:
        ax.grid(
            True,
            which=S['grid_which'],
            color=S['grid_color'],
            alpha=S['grid_alpha'],
            linestyle=S['grid_linestyle'],
            linewidth=S['grid_linewidth'],
        )

    # --- Plotting ---
    panel_key = list(data_dict.keys())[0]
    panel = data_dict[panel_key]

    for i, (series_name, arrays) in enumerate(panel['series'].items()):
        ax.plot(
            arrays['x'],                         # temperature
            arrays['y'],                         # pressure
            color=S['colors'][i % len(S['colors'])],
            linewidth=S['linewidth'],
            linestyle=S['linestyle'],
            marker=S['marker'],
            label=series_name if series_name else None,
        )

    # --- Apply meta (axis labels, scales, limits) ---
    meta = panel.get('meta', {})
    xlabel = meta.get('xlabel', 'Temperature (K)')
    ylabel = meta.get('ylabel', 'Pressure (hPa)')
    title  = meta.get('title',  'Temperature')
    xscale = meta.get('xscale', S['xscale'])
    yscale = meta.get('yscale', S['yscale'])
    xlim   = meta.get('xlim',   S['xlim'])
    ylim   = meta.get('ylim',   S['ylim'])

    ax.set_xlabel(xlabel, fontsize=S['label_fontsize'])
    ax.set_ylabel(ylabel, fontsize=S['label_fontsize'])
    ax.set_title(title,   fontsize=S['title_fontsize'])
    ax.set_xscale(xscale)
    ax.set_yscale(yscale)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)   # ylim already encodes inversion: [surface_hPa, toa_hPa]

    # Legend (disabled by default — reference has no legend)
    # ax.legend(fontsize=S['legend_fontsize'], frameon=S['legend_frameon'],
    #           loc=S['legend_loc'], ncol=S['legend_ncol'])

    fig.tight_layout()

    return fig, axes


# ------------------------------------------------------------------ #
# SYNTHETIC DEMO DATA                                                  #
# 4 atmospheric temperature profiles on a pressure grid               #
# Mimics structure seen in ExoCAM/climate GCM output                  #
# Replace with real data from plot-data-extractor output.             #
# ------------------------------------------------------------------ #

def _synthetic_profile(t_surf, t_strat, p_trop=200.0, t_trop=185.0):
    """Generate a plausible T(p) profile with troposphere + stratosphere."""
    p = np.logspace(np.log10(1000), np.log10(0.008), 120)
    # Troposphere: linear-ish in log-p from surface to tropopause
    lp = np.log10(p)
    lp_surf = np.log10(1000)
    lp_trop = np.log10(p_trop)
    lp_toa  = np.log10(0.008)
    t = np.where(
        p >= p_trop,
        t_trop + (t_surf - t_trop) * (lp - lp_trop) / (lp_surf - lp_trop),
        t_trop + (t_strat - t_trop) * (lp - lp_trop) / (lp_toa - lp_trop),
    )
    return p, t

_p0, _t0 = _synthetic_profile(t_surf=255, t_strat=195)
_p1, _t1 = _synthetic_profile(t_surf=265, t_strat=190, p_trop=150)
_p2, _t2 = _synthetic_profile(t_surf=250, t_strat=183)
_p3, _t3 = _synthetic_profile(t_surf=285, t_strat=192, p_trop=100)

demo_data = {
    'panel_0': {
        'series': {
            'run_A': {'x': _t0, 'y': _p0},
            'run_B': {'x': _t1, 'y': _p1},
            'run_C': {'x': _t2, 'y': _p2},
            'run_D': {'x': _t3, 'y': _p3},
        },
        'meta': {
            'xlabel': 'Temperature (K)',
            'ylabel': 'Pressure (hPa)',
            'title':  'Temperature',
            'xscale': 'linear',
            'yscale': 'log',
            'xlim':   [170, 295],
            'ylim':   [1050, 8e-3],
        },
    },
}


if __name__ == '__main__':
    fig, axes = plot_template(data_dict=demo_data)
    plt.savefig(Path(__file__).stem + '_demo.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f'Demo saved: {Path(__file__).stem}_demo.png')
