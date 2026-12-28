# %% [markdown]
# # Class NN: <title>
#
# *<Disease> · <one-line summary of what this class's work established>*

# %% [markdown]
# ## Background and rationale
#
# <Why this step, what it has to establish, and what earlier classes handed to it.>

# %% [markdown]
# ## Inputs
#
# - <Input, with its accession, URL or relative path, and a date if it was queried live.>

# %% [markdown]
# ## Methods
#
# Every choice that can change a result is in the next cell, with its reason.

# %% tags=["parameters"]
EXAMPLE_THRESHOLD = 10   # <what it controls, and why this value>

# %%
from pathlib import Path

import pandas as pd
from IPython.display import Markdown, display

DATA = Path("data")
DATA.mkdir(exist_ok=True)
OUTPUTS = Path("outputs")
OUTPUTS.mkdir(exist_ok=True)


def md_table(df: pd.DataFrame, index: bool = True) -> Markdown:
    """A data frame as a markdown table, so it renders on GitHub."""
    d = df.reset_index() if index else df
    head = "| " + " | ".join(map(str, d.columns)) + " |"
    rule = "|" + "|".join("---" for _ in d.columns) + "|"
    rows = ["| " + " | ".join(map(str, r)) + " |" for r in d.itertuples(index=False)]
    return Markdown("\n".join([head, rule, *rows]))

# %% [markdown]
# <A step: what it does and why.>

# %% tags=["show"]
# <The short cell where a parameter takes effect.>

# %% [markdown]
# ## Results
#
# <What was found. A sentence beside each figure or table saying what it shows.>

# %% [markdown]
# ## Outputs
#
# - `outputs/<file>`: <what it is, and which class uses it>
#
# **Not done:** <what this work did not do, and why.>
