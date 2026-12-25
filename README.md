# hhbar

A text-only progress bar in one file, with no dependencies.

Examples and API reference: <https://rhedak.github.io/hhbar/>

```bash
pip install hhbar
```

```python
from time import sleep
from hhbar import progressbar, tprint

for i in range(200):
    progressbar(i, 200, mode='remaining', print_prefix='working')
    sleep(.02)
progressbar(200, 200, mode='remaining', print_prefix='working', persist=True)

tprint('loading...')  # the next tprint overwrites this
tprint('done')
```

`mode` is `'perc'` (default), `'elapsed'` or `'remaining'`. The timer restarts whenever `i` is 0; use
`ProgressBar()` to get a bar with its own timer, for example in nested loops.

No installation needed either: copy `hhbar.py` into your project.

hhbar replaces `tprint` and `progressbar` from [hhpy](https://github.com/rhedak/hhpy).
