"""
hhbar - a text-only progress bar with no dependencies.

tprint() prints a line that the next tprint() overwrites, progressbar() draws a bar with it.
"""
import datetime
import math
import time

__all__ = ['tprint', 'progressbar', 'ProgressBar']
__version__ = '0.1.0'

_MODES = ('perc', 'remaining', 'elapsed')
_R_LOCS = ('front', 'end')

# length of the last tprint, needed to blank out its leftovers
_last_len = 0


def tprint(*args, sep: str = ' ', r_loc: str = 'front', **kwargs) -> None:
    """
    print(), but the next tprint() overwrites the output. Call tprint() without arguments to clear the line.

    :param args: what to print
    :param sep: separator between args
    :param r_loc: where to put the carriage return, 'front' or 'end'. Some consoles clear the line on a carriage
        return at the end, use 'front' for those.
    :param kwargs: passed to print()
    """
    global _last_len

    if r_loc not in _R_LOCS:
        raise ValueError(f'r_loc must be one of {_R_LOCS}')

    text = sep.join(str(arg) for arg in args)
    padded = text.ljust(_last_len)
    # without a newline the output would otherwise stay in the buffer
    kwargs.setdefault('flush', True)

    if r_loc == 'front':
        print('\r' + padded, end='', **kwargs)
        if not text:
            print('', end='\r', **kwargs)
    else:
        print(padded, end='\r', **kwargs)

    _last_len = len(text)


def _format_seconds(seconds: float) -> str:
    """h:mm:ss.t"""
    whole, tenths = divmod(int(seconds * 10), 10)
    return f'{datetime.timedelta(seconds=whole)}.{tenths}'


class ProgressBar:
    """
    A progress bar with its own timer. Use the ready-made progressbar unless you need separate timers,
    e.g. for nested loops. The timer starts when the object is created and restarts on every call with i=0.
    """

    def __init__(self):
        self.reset()

    def reset(self) -> None:
        """restart the timer"""
        self._start = time.monotonic()

    def __call__(self, i: int = 1, i_max: int = 1, symbol: str = '=', empty_symbol: str = '_', mid: str = None,
                 mode: str = 'perc', print_prefix: str = '', p_step: int = 1, printf=tprint,
                 persist: bool = False, **kwargs) -> None:
        """
        Draw the bar for iteration i of i_max.

        :param i: current iteration
        :param i_max: number of iterations
        :param symbol: symbol for finished blocks
        :param empty_symbol: symbol for unfinished blocks
        :param mid: text for the middle of the bar, overrides mode
        :param mode: what to show in the middle: 'perc', 'remaining' or 'elapsed' time
        :param print_prefix: text in front of the bar
        :param p_step: percent per block, larger values give a shorter bar
        :param printf: function used to print the bar
        :param persist: keep the bar on screen once i reaches i_max
        :param kwargs: passed to printf
        """
        if mode not in _MODES:
            raise ValueError(f'mode must be one of {_MODES}')
        if i == 0:
            self.reset()

        # nothing to do counts as done
        fraction = i / i_max if i_max else 1.
        percent = max(0, min(100, math.floor(fraction * 100)))

        if mid is None:
            if mode == 'perc':
                mid = f'{fraction * 100:6.2f}%'
            else:
                elapsed = time.monotonic() - self._start
                if fraction <= 0 or i >= i_max:
                    mid = _format_seconds(elapsed)
                elif mode == 'remaining':
                    mid = '-' + _format_seconds(elapsed / fraction - elapsed)
                else:
                    mid = f'{_format_seconds(elapsed)} / {_format_seconds(elapsed / fraction)}'

        # the bar has two halves of 50 percent each, left and right of mid
        width = 50 // p_step

        def half(done: int) -> str:
            blocks = min(width, math.ceil(max(0, done) / p_step))
            return symbol * blocks + empty_symbol * (width - blocks)

        if print_prefix and not print_prefix.endswith((':', ': ', '\n')):
            print_prefix += ': '

        printf(f'{print_prefix}|{half(percent)}{mid}{half(percent - 50)}|', **kwargs)

        if persist and i == i_max:
            print(file=kwargs.get('file'))


progressbar = ProgressBar()
