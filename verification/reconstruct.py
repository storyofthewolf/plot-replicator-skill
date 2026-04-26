"""
reconstruct.py
==============
Full reconstruction workflow: loads extracted data and feeds it into
a style template to reproduce the reference figure.

This is the composability bridge between the two skills:
  plot-data-extractor  →  data_dict  →  plot-style-replicator template

Usage (always run from the repo root)
--------------------------------------
    python verification/reconstruct.py --figure turbet2021_fig2
    python verification/reconstruct.py --figure turbet2021_fig2 --iter 2 --dpi 300
    python verification/reconstruct.py --figure turbet2021_fig2 \
        --style path/to/my_custom_style.py

Expected file locations (relative to repo root)
------------------------------------------------
    data-extractor/extracted/<figure_name>_extracted.py   ← data_dict source
    style-replicator/generated/<figure_name>_style.py     ← plot_template source
    verification/<figure_name>_reconstruction_iter<N>.png ← output
    examples/reference_figures/<figure_name>.png          ← compare against this
"""

import argparse
import importlib.util
import matplotlib.pyplot as plt
from pathlib import Path


# Repo root is one level above this file (verification/)
REPO_ROOT = Path(__file__).parent.parent


def _load_module_from_file(module_name: str, file_path: Path):
    """Load a Python file as a module by file path — no package required."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Expected file not found: {file_path}\n"
            f"Check that the figure name is correct and the file is in place."
        )
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    mod  = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_extraction(figure_name: str, extracted_dir: Path) -> dict:
    """
    Load data_dict from a generated <figure_name>_extracted.py file.

    Parameters
    ----------
    figure_name   : base name, e.g. 'turbet2021_fig2'
    extracted_dir : path to data-extractor/extracted/ (relative to repo root)

    Returns
    -------
    data_dict : the extracted data dict defined in the file
    """
    file_path = REPO_ROOT / extracted_dir / f'{figure_name}_extracted.py'
    mod = _load_module_from_file(f'{figure_name}_extracted', file_path)
    if not hasattr(mod, 'data_dict'):
        raise AttributeError(
            f"{file_path} does not define a 'data_dict' variable.\n"
            f"Re-run the data-extractor skill to regenerate the file."
        )
    return mod.data_dict


def load_style(figure_name: str, style_path: Path | None,
               generated_dir: Path) -> object:
    """
    Load plot_template from a generated <figure_name>_style.py file.

    Parameters
    ----------
    figure_name   : base name, e.g. 'turbet2021_fig2'
    style_path    : explicit .py file path override (or None to auto-infer)
    generated_dir : path to style-replicator/generated/ (relative to repo root)

    Returns
    -------
    module containing plot_template()
    """
    if style_path is not None:
        file_path = Path(style_path)          # user supplied explicit path
        if not file_path.is_absolute():
            file_path = REPO_ROOT / file_path
    else:
        file_path = REPO_ROOT / generated_dir / f'{figure_name}_style.py'

    mod = _load_module_from_file(f'{figure_name}_style', file_path)
    if not hasattr(mod, 'plot_template'):
        raise AttributeError(
            f"{file_path} does not define a 'plot_template' function.\n"
            f"Re-run the style-replicator skill to regenerate the file."
        )
    return mod


def reconstruct(
    figure_name:   str,
    style_path:    str | None = None,
    style_override: dict | None = None,
    extracted_dir: Path = Path('data-extractor/extracted'),
    generated_dir: Path = Path('style-replicator/generated'),
    output_dir:    Path = Path('verification'),
    iteration:     int  = 1,
    dpi:           int  = 150,
) -> tuple:
    """
    Load extracted data_dict and render it through a style template.

    Parameters
    ----------
    figure_name    : base name shared by both generated files,
                     e.g. 'turbet2021_fig2'
                     → loads  data-extractor/extracted/turbet2021_fig2_extracted.py
                     → loads  style-replicator/generated/turbet2021_fig2_style.py
    style_path     : optional path to a .py style file, overrides auto-inference
                     e.g. 'style-replicator/generated/my_custom_style.py'
    style_override : dict of STYLE key overrides passed to plot_template()
                     e.g. {'linewidth': 2.0, 'tick_labelsize': 9}
    extracted_dir  : directory containing *_extracted.py (relative to repo root)
    generated_dir  : directory containing *_style.py (relative to repo root)
    output_dir     : directory where reconstruction PNG is saved
    iteration      : integer appended to output filename for tracking iterations
    dpi            : resolution of saved PNG

    Returns
    -------
    fig   : matplotlib.figure.Figure
    axes  : list of matplotlib.axes.Axes
    """

    # --- Load extracted data ---
    print(f'\n[reconstruct] figure      : {figure_name}')
    print(f'[reconstruct] extracted   : {REPO_ROOT / extracted_dir}')
    data_dict = load_extraction(figure_name, extracted_dir)
    print(f'[reconstruct] data_dict   : {list(data_dict.keys())} loaded')

    # --- Load style template ---
    print(f'[reconstruct] style dir   : {REPO_ROOT / generated_dir}')
    style_mod = load_style(figure_name, style_path, generated_dir)
    print(f'[reconstruct] plot_template loaded')

    # --- Render ---
    print(f'[reconstruct] rendering...')
    fig, axes = style_mod.plot_template(
        data_dict=data_dict,
        style_override=style_override,
    )

    # --- Save ---
    abs_output = REPO_ROOT / output_dir
    abs_output.mkdir(parents=True, exist_ok=True)
    out_path = abs_output / f'{figure_name}_reconstruction_iter{iteration}.png'
    fig.savefig(out_path, dpi=dpi, bbox_inches='tight')

    print(f'[reconstruct] saved       : {out_path}')
    ref_path = REPO_ROOT / 'examples' / 'reference_figures' / f'{figure_name}.png'
    print(f'[reconstruct] compare vs  : {ref_path}')

    return fig, axes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description=(
            'Reconstruct a reference figure from extracted data + style template.\n'
            'Run from the repo root:\n'
            '  python verification/reconstruct.py --figure turbet2021_fig2'
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        '--figure', required=True,
        help=(
            'Figure base name (no path, no extension). '
            'e.g. "turbet2021_fig2" loads '
            'data-extractor/extracted/turbet2021_fig2_extracted.py and '
            'style-replicator/generated/turbet2021_fig2_style.py'
        ),
    )
    parser.add_argument(
        '--style', default=None,
        help=(
            'Optional path to a style .py file, overriding auto-inference. '
            'e.g. "style-replicator/generated/my_custom_style.py"'
        ),
    )
    parser.add_argument(
        '--iter', default=1, type=int,
        help='Iteration number appended to the output filename (default: 1)',
    )
    parser.add_argument(
        '--dpi', default=150, type=int,
        help='Resolution of the saved PNG (default: 150)',
    )
    args = parser.parse_args()

    fig, axes = reconstruct(
        figure_name=args.figure,
        style_path=args.style,
        iteration=args.iter,
        dpi=args.dpi,
    )
    plt.show()
