# === EXTRACTED DATA: temp_profile ===
# Reference:  Screenshot_2026-04-25_at_9_04_28_PM.png
# Generated:  2026-04-25  iter2  (x-axis calibration corrected)
# Skill:      [DATA-EXTRACTOR ACTIVE]
#
# Reconstruction:
#   from temp_profile_extracted import data_dict
#   from temp_profile_style import plot_template
#   fig, axes = plot_template(data_dict=data_dict)
#
# ── CALIBRATION SUMMARY ──────────────────────────────────────────────
# Image size: 1198 × 1364 px
# Axes bounding box (px): left=167, right=1154, top=90, bottom=1241
#
# X-AXIS (Temperature, linear):
#   Tick pixel positions measured:
#     px=232.5  →  180 K
#     px=398.0  →  200 K
#     px=563.5  →  220 K
#     px=729.5  →  240 K
#     px=893.5  →  260 K
#     px=1059.5 →  280 K
#   Inter-tick spacings: 165.5, 165.5, 166.0, 164.0, 166.0 px / 20 K
#   Mean: 165.40 px / 20 K  →  8.270 px / K
#   Transform: T(px) = 180.0 + (px - 232.5) / 8.270
#   Calibration error at tick positions: max 0.10 K
#   Full axis range: 172.1 K (left spine) to 291.4 K (right spine)
#
# Y-AXIS (Pressure, log, inverted):
#   Tick pixel positions measured:
#     py=135  →  0.01  hPa
#     py=347  →  0.1   hPa
#     py=556  →  1.0   hPa
#     py=767  →  10    hPa
#     py=977  →  100   hPa
#     py=1188 →  1000  hPa
#   Transform: log10(P) = 0.004752 * py - 2.643943
#              P(py) = 10^(0.004752*py - 2.643943)
#   Calibration error: max 1.1% at any anchor
#
# Extraction method: pixel-level RGB color classification, step=3 rows,
# resampled to ~55-point log-uniform pressure grid.
# Per-series bottom limits applied to avoid misclassification in overlap zone.
# ─────────────────────────────────────────────────────────────────────

import numpy as np
import pandas as pd
from pathlib import Path


data_dict = {
    'panel_0': {
        'series': {

            # series_0: BLUE (matplotlib C0, #1f77b4)
            # Cold profile. TOA T~182K, stratopause ~198K near 0.1 hPa,
            # cold point ~179.6K near 10-15 hPa, surface ~261K.
            # Note: terminates ~789 hPa (curve exits plot or merges with others).
            'series_0': {
                'x': np.array([
                    182.42, 183.81, 185.14, 187.01, 189.49, 191.00, 192.82,
                    194.17, 196.14, 197.47, 198.20, 198.50, 198.26, 196.99,
                    195.18, 192.94, 190.46, 187.48, 185.50, 183.93, 183.20,
                    183.33, 183.39, 183.33, 183.51, 183.69, 183.69, 183.69,
                    183.57, 183.14, 182.36, 181.51, 180.42, 179.76, 179.58,
                    179.82, 180.42, 181.30, 182.00, 182.66, 183.33, 184.44,
                    186.35, 188.28, 190.88, 193.48, 198.02, 204.73, 214.48,
                    223.53, 233.08, 244.93, 255.39, 261.32, 261.32,
                ]),
                'y': np.array([
                    0.01085, 0.01366, 0.01663, 0.02093, 0.02633, 0.03207, 0.03905,
                    0.04601, 0.05983, 0.07285, 0.09167, 0.1116,  0.1405,  0.171,
                    0.2152,  0.2621,  0.3191,  0.4016,  0.489,   0.6153,  0.7492,
                    0.9428,  1.148,   1.445,   1.759,   2.364,   2.695,   3.282,
                    4.13,    5.029,   6.328,   7.705,   9.696,   11.81,   14.38,
                    18.09,   22.03,   27.72,   33.75,   42.47,   51.72,   62.98,
                    81.89,   96.5,    121.4,   147.9,   186.0,   226.5,   285.1,
                    347.1,   422.7,   531.9,   647.7,   788.7,   788.7,
                ]),
            },

            # series_1: ORANGE (matplotlib C1, #ff7f0e)
            # Warmest upper stratosphere: T~205K at TOA; distinct isothermal
            # layer ~226K at 20-100 hPa (possible stratospheric warming or
            # volcanic forcing); troposphere ~262K surface.
            # Terminates ~899 hPa.
            'series_1': {
                'x': np.array([
                    205.21, 204.12, 203.22, 201.64, 200.07, 198.14, 196.51,
                    194.81, 192.94, 191.37, 189.07, 187.38, 185.80, 184.05,
                    182.30, 181.03, 180.18, 179.88, 180.06, 180.24, 180.30,
                    181.21, 181.33, 182.30, 183.69, 185.80, 187.86, 190.58,
                    192.88, 195.72, 198.32, 201.34, 204.30, 207.45, 211.98,
                    214.40, 218.21, 221.29, 224.44, 226.19, 226.86, 226.49,
                    226.07, 226.01, 226.86, 230.06, 234.23, 239.73, 244.75,
                    250.19, 256.72, 261.14, 261.92, 257.51,
                ]),
                'y': np.array([
                    0.01085, 0.01366, 0.01663, 0.02093, 0.02548, 0.03207, 0.03905,
                    0.04755, 0.05983, 0.07285, 0.09473, 0.1154,  0.1405,  0.171,
                    0.2152,  0.2621,  0.3191,  0.4016,  0.489,   0.6153,  0.679,
                    1.353,   1.445,   1.759,   2.142,   2.695,   3.282,   4.13,
                    5.029,   6.328,   7.705,   9.696,   11.81,   14.38,   18.69,
                    22.03,   27.72,   33.75,   42.47,   51.72,   62.98,   79.24,
                    96.5,    121.4,   147.9,   186.0,   226.5,   285.1,   347.1,
                    422.7,   531.9,   647.7,   815.0,   899.3,
                ]),
            },

            # series_2: GREEN (matplotlib C2, #2ca02c)
            # Moderately cold profile. TOA T~187K; cold point ~177.5K near 15 hPa;
            # strong tropospheric lapse rate; surface ~257K.
            # Terminates ~992 hPa (deepest of the four series).
            'series_2': {
                'x': np.array([
                    186.77, 187.07, 187.26, 187.98, 188.79, 189.85, 190.04,
                    190.52, 190.40, 190.28, 189.61, 188.95, 187.92, 186.77,
                    185.38, 184.05, 182.00, 181.75, 181.21, 180.79, 180.60,
                    180.60, 180.73, 180.73, 180.73, 180.67, 180.67, 180.73,
                    180.73, 180.60, 180.36, 179.88, 178.97, 178.31, 177.70,
                    177.46, 177.58, 177.94, 178.37, 179.13, 180.09, 182.12,
                    186.62, 191.57, 198.38, 204.91, 213.31, 220.99, 229.82,
                    236.47, 242.21, 248.44, 253.64, 256.84, 245.60,
                ]),
                'y': np.array([
                    0.01085, 0.01366, 0.01663, 0.02093, 0.02548, 0.03424, 0.03905,
                    0.04755, 0.05983, 0.07285, 0.09167, 0.1116,  0.1405,  0.171,
                    0.2152,  0.2708,  0.3639,  0.4016,  0.489,   0.6153,  0.7492,
                    0.9428,  1.148,   1.445,   1.759,   2.142,   2.695,   3.282,
                    4.13,    5.029,   6.328,   7.705,   9.696,   11.81,   14.38,
                    18.09,   22.03,   27.72,   33.75,   42.47,   51.72,   62.98,
                    79.24,   96.5,    121.4,   147.9,   186.0,   226.5,   285.1,
                    347.1,   422.7,   531.9,   647.7,   815.0,   992.4,
                ]),
            },

            # series_3: RED (matplotlib C3, #d62728)
            # Warmest troposphere: surface T~286K; strong lapse rate; TOA T~196K.
            # Monotonically increasing T with depth below ~0.4 hPa.
            # Terminates ~992 hPa.
            'series_3': {
                'x': np.array([
                    195.78, 194.51, 193.42, 191.91, 190.58, 189.37, 189.01,
                    188.65, 188.65, 188.71, 188.34, 187.86, 187.13, 186.05,
                    184.72, 183.63, 182.84, 182.42, 182.66, 183.20, 183.81,
                    184.78, 185.80, 187.38, 188.89, 190.58, 192.70, 194.57,
                    196.57, 198.20, 199.95, 201.52, 203.76, 205.94, 208.23,
                    211.08, 213.31, 216.09, 218.69, 221.96, 224.74, 227.76,
                    231.51, 234.78, 238.83, 242.88, 248.62, 254.37, 261.68,
                    268.03, 274.20, 280.60, 284.59, 285.62, 282.48,
                ]),
                'y': np.array([
                    0.01085, 0.01366, 0.01663, 0.02093, 0.02548, 0.03207, 0.03905,
                    0.04755, 0.05983, 0.07285, 0.09167, 0.1116,  0.1405,  0.171,
                    0.2152,  0.2621,  0.3191,  0.4016,  0.489,   0.6153,  0.7492,
                    0.9428,  1.148,   1.445,   1.759,   2.142,   2.695,   3.282,
                    4.13,    5.029,   6.328,   7.705,   9.696,   11.81,   14.38,
                    18.09,   22.03,   27.72,   33.75,   42.47,   51.72,   62.98,
                    79.24,   96.5,    121.4,   147.9,   186.0,   226.5,   285.1,
                    347.1,   422.7,   531.9,   647.7,   815.0,   992.4,
                ]),
            },
        },

        'meta': {
            'xlabel': 'Temperature (K)',
            'ylabel': 'Pressure (hPa)',
            'title':  'Temperature',
            'xscale': 'linear',
            'yscale': 'log',
            'xlim':   [170, 295],
            'ylim':   [1050, 8e-3],
            'xunits': 'K',
            'yunits': 'hPa',
        },

        'confidence': {
            'series_0': 'medium',
            'series_1': 'medium',
            'series_2': 'medium',
            'series_3': 'high',
            'precision_note': (
                'iter2 — x-axis calibration corrected via pixel-level tick measurement. '
                'T precision: ±1-2 K (8.27 px/K, max calibration residual 0.10 K). '
                'P precision: ±1% near decade ticks, ±5-10% between decades. '
                'Bottom-row misclassification removed via per-series py cutoffs. '
                'Last point of each series may reflect color confusion near overlap zone.'
            ),
        },
    },
}


# ------------------------------------------------------------------ #
# SAVE FUNCTION                                                        #
# ------------------------------------------------------------------ #

def save():
    output_dir = Path(__file__).parent

    np.savez(
        output_dir / 'temp_profile_extracted.npz',
        **{
            f"{panel}__{series}__{axis}": data_dict[panel]['series'][series][axis]
            for panel in data_dict
            for series in data_dict[panel]['series']
            for axis in data_dict[panel]['series'][series]
        }
    )

    for panel_key, panel in data_dict.items():
        rows = []
        for series_name, arrays in panel['series'].items():
            for i in range(len(arrays['x'])):
                rows.append({
                    'panel':          panel_key,
                    'series':         series_name,
                    'temperature_K':  arrays['x'][i],
                    'pressure_hPa':   arrays['y'][i],
                })
        df = pd.DataFrame(rows)
        df.to_csv(output_dir / f'temp_profile_{panel_key}.csv', index=False)

    print('Extraction saved to', output_dir)


# Extraction confidence report (iter2):
#   Panel 0:
#     - series_0 (blue):   MEDIUM — clean; terminates ~789 hPa (merges with green/orange)
#     - series_1 (orange): MEDIUM — warm strat layer (226K, 20-100 hPa) well captured;
#                                   last point (258K at 899 hPa) may be artifact
#     - series_2 (green):  MEDIUM — coldest tropopause (177.5K); last pt likely artifact
#     - series_3 (red):    HIGH   — cleanest separation; warm surface world confirmed
#   Calibration (iter2 — pixel-measured):
#     - X-axis: 6 ticks measured at pixel level; max residual 0.10 K; 8.270 px/K
#     - Y-axis: 6 decade anchors; max residual 1.1%; log transform verified
#   Known limitations:
#     - Last 1-2 points of each series affected by color-overlap near surface
#     - series_1 isothermal layer (226K, 20-100 hPa) is a physically interesting
#       feature — verify against source GCM output (volcanic? chemistry?)


if __name__ == '__main__':
    save()
