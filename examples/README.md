# examples/

Reference figures and rendered outputs used for skill testing and
visual regression comparison.

## Directory structure

```
examples/
├── reference_figures/    input images fed to the skill
└── example_outputs/      rendered PNGs from generated templates
```

## reference_figures/

Store the original plot images here, named to match the generated template:

```
reference_figures/
├── turbet2021_fig2.png
├── wolszczan1992_fig3.png
└── my_agu_poster_panel.png
```

Supported formats: PNG, PDF (single page), JPG.
Higher resolution images give Claude more to work with for font size
and tick detail inference.

## example_outputs/

Store rendered outputs from each iteration here:

```
example_outputs/
├── turbet2021_fig2_iter1.png
├── turbet2021_fig2_iter2.png   ← refined after follow-up
└── turbet2021_fig2_final.png
```

## Visual regression workflow

When the skill or base_template.py is updated, re-run all generated
templates against their reference figures and visually compare:

```python
# quick regression check script
from pathlib import Path
import importlib, matplotlib.pyplot as plt, numpy as np

generated_dir = Path('generated')
for fpath in generated_dir.glob('*_style.py'):
    mod = importlib.import_module(f'generated.{fpath.stem}')
    # Pass minimal synthetic data matching the expected structure
    fig, _ = mod.plot_template(data_dict={})
    fig.savefig(f'examples/example_outputs/{fpath.stem}_regression.png',
                dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f'rendered {fpath.stem}')
```

Compare outputs against reference_figures/ manually or with an image
diff tool.
