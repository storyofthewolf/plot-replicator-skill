"""
style_presets.py
================
Reusable style_override dicts for common figure conventions.

Usage
-----
    from templates.style_presets import AGU, LAB_DEFAULT

    fig, axes = plot_template(data_dict, style_override=AGU)

    # Or merge presets with per-figure tweaks:
    my_style = {**AGU, 'linewidth': 2.0, 'colors': ['#003366', '#cc0000']}
    fig, axes = plot_template(data_dict, style_override=my_style)
"""

# --------------------------------------------------------------------------- #
# AGU (American Geophysical Union) journal style                               #
# Single-column figure: 3.5 in wide. Double-column: 7.0 in.                   #
# --------------------------------------------------------------------------- #
AGU_SINGLE = {
    'fig_width':       3.5,
    'fig_height':      2.8,
    'label_fontsize':  8,
    'title_fontsize':  9,
    'tick_labelsize':  7,
    'legend_fontsize': 7,
    'linewidth':       1.0,
    'spine_top':       False,
    'spine_right':     False,
    'tick_direction':  'out',
    'tick_length':     3.0,
    'minor_ticks':     True,
}

AGU_DOUBLE = {
    **AGU_SINGLE,
    'fig_width':  7.0,
    'fig_height': 4.5,
}

# --------------------------------------------------------------------------- #
# AMS (American Meteorological Society) journal style                          #
# --------------------------------------------------------------------------- #
AMS = {
    'fig_width':       3.3,
    'fig_height':      2.6,
    'font_family':     'sans-serif',
    'label_fontsize':  8,
    'title_fontsize':  9,
    'tick_labelsize':  7,
    'legend_fontsize': 7,
    'linewidth':       0.8,
    'spine_top':       False,
    'spine_right':     False,
    'tick_direction':  'in',
    'tick_length':     3.5,
    'minor_ticks':     True,
}

# --------------------------------------------------------------------------- #
# Nature / Science style (approximate)                                         #
# --------------------------------------------------------------------------- #
NATURE = {
    'fig_width':       3.5,
    'fig_height':      3.0,
    'font_family':     'sans-serif',
    'label_fontsize':  7,
    'title_fontsize':  8,
    'tick_labelsize':  6,
    'legend_fontsize': 6,
    'linewidth':       0.75,
    'spine_top':       False,
    'spine_right':     False,
    'tick_direction':  'out',
    'tick_length':     2.5,
    'tick_width':      0.5,
    'minor_ticks':     False,
}

# --------------------------------------------------------------------------- #
# Presentation / talk style (large fonts, thick lines)                         #
# --------------------------------------------------------------------------- #
TALK = {
    'fig_width':       8.0,
    'fig_height':      5.5,
    'font_family':     'sans-serif',
    'label_fontsize':  16,
    'title_fontsize':  18,
    'tick_labelsize':  13,
    'legend_fontsize': 13,
    'linewidth':       2.5,
    'markersize':      8,
    'spine_top':       False,
    'spine_right':     False,
    'tick_direction':  'out',
    'tick_length':     5.0,
    'tick_width':      1.2,
    'minor_ticks':     False,
}

# --------------------------------------------------------------------------- #
# Dark background (poster / presentation on dark slide)                        #
# --------------------------------------------------------------------------- #
DARK = {
    **TALK,
    'fig_facecolor':   '#1c1c1c',
    'axes_facecolor':  '#1c1c1c',
    'colors':          ['#4fc3f7', '#ff8a65', '#a5d6a7', '#f48fb1'],
    'grid':            True,
    'grid_color':      '#444444',
    'grid_alpha':      0.6,
}

# --------------------------------------------------------------------------- #
# ExoCAM / ExoRT lab default (populate from your own conventions)              #
# --------------------------------------------------------------------------- #
EXOCAM = {
    'fig_width':       7.0,
    'fig_height':      5.0,
    'font_family':     'sans-serif',
    'label_fontsize':  11,
    'title_fontsize':  12,
    'tick_labelsize':  10,
    'legend_fontsize': 9,
    'linewidth':       1.5,
    'spine_top':       False,
    'spine_right':     False,
    'tick_direction':  'out',
    'tick_length':     4.0,
    'minor_ticks':     True,
    'grid':            False,
    # Add your lab color palette here:
    'colors':          ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728',
                        '#9467bd', '#8c564b', '#e377c2', '#7f7f7f'],
}
