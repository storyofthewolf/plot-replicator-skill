"""
extractor_output_template.py
============================
Template for saving data extracted by the plot-data-extractor Claude skill.

Claude generates a filled copy of the data_dict and places it inline.
Copy that dict here, fill in the figure name, and run this script to
persist the extraction as .npz and .csv.

The data_dict structure is the shared contract with the plot-style-replicator
skill — pass it directly to plot_template(data_dict=data_dict) for reconstruction.
"""

import numpy as np
import pandas as pd
from pathlib import Path

# Reference figure this data was extracted from
FIGURE_NAME = 'replace_with_figure_name'   # e.g. 'turbet2021_fig2'
EXTRACTION_DATE = 'YYYY-MM-DD'
ITERATION = 'iter1'

# ------------------------------------------------------------------ #
# DATA DICT — paste Claude's output here                              #
# Structure: data_dict[panel_key]['series'][series_name]['x'/'y'/...] #
# ------------------------------------------------------------------ #
data_dict = {
    'panel_0': {
        'series': {
            'series_0': {
                'x': np.array([]),    # fill with extracted x values
                'y': np.array([]),    # fill with extracted y values
                # 'yerr': np.array([]),  # uncomment if error bars present
                # 'xerr': np.array([]),
            },
        },
        'meta': {
            'xlabel': '',
            'ylabel': '',
            'title':  '',
            'xscale': 'linear',
            'yscale': 'linear',
            'xlim':   [None, None],
            'ylim':   [None, None],
            'xunits': None,
            'yunits': None,
        },
        'confidence': {
            'series_0': 'high',
            'precision_note': '',
        },
    },
}


# ------------------------------------------------------------------ #
# SAVE TO DISK                                                        #
# ------------------------------------------------------------------ #
def save_extraction(data_dict: dict, figure_name: str, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # --- .npz: flat key structure panel__series__axis ---
    npz_data = {}
    for panel_key, panel in data_dict.items():
        for series_name, arrays in panel['series'].items():
            for axis_key, arr in arrays.items():
                flat_key = f"{panel_key}__{series_name}__{axis_key}"
                npz_data[flat_key] = arr

    npz_path = output_dir / f'{figure_name}_extracted.npz'
    np.savez(npz_path, **npz_data)
    print(f'Saved .npz  → {npz_path}')

    # --- .csv: long format, one file per panel ---
    for panel_key, panel in data_dict.items():
        rows = []
        for series_name, arrays in panel['series'].items():
            n = len(arrays['x'])
            for i in range(n):
                row = {
                    'panel':  panel_key,
                    'series': series_name,
                    'x':      arrays['x'][i],
                    'y':      arrays['y'][i],
                }
                if 'yerr' in arrays:
                    err = arrays['yerr']
                    row['yerr'] = err[i] if err.ndim == 1 else str(err[:, i].tolist())
                if 'xerr' in arrays:
                    err = arrays['xerr']
                    row['xerr'] = err[i] if err.ndim == 1 else str(err[:, i].tolist())
                rows.append(row)

        csv_path = output_dir / f'{figure_name}_{panel_key}.csv'
        pd.DataFrame(rows).to_csv(csv_path, index=False)
        print(f'Saved .csv  → {csv_path}')


def load_extraction(figure_name: str, output_dir: Path) -> dict:
    """
    Reload a saved extraction back into the data_dict structure.
    Meta and confidence blocks are not persisted in .npz — reload
    from the original script or re-run the extractor if needed.
    """
    npz_path = output_dir / f'{figure_name}_extracted.npz'
    npz = np.load(npz_path)

    data_dict = {}
    for flat_key in npz.files:
        panel_key, series_name, axis_key = flat_key.split('__')
        data_dict.setdefault(panel_key, {'series': {}})
        data_dict[panel_key]['series'].setdefault(series_name, {})
        data_dict[panel_key]['series'][series_name][axis_key] = npz[flat_key]

    return data_dict


if __name__ == '__main__':
    output_dir = Path('data-extractor/extracted')
    save_extraction(data_dict, FIGURE_NAME, output_dir)

    # Verify round-trip
    reloaded = load_extraction(FIGURE_NAME, output_dir)
    print(f'\nRound-trip check — panels: {list(reloaded.keys())}')
    for panel_key, panel in reloaded.items():
        for series_name, arrays in panel['series'].items():
            print(f'  {panel_key} / {series_name}: '
                  f'x={arrays["x"].shape}  y={arrays["y"].shape}')
