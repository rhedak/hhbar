import io

import pytest

import hhbar


def bar(*args, **kwargs):
    out = []
    hhbar.ProgressBar()(*args, printf=out.append, **kwargs)
    return out[0]


@pytest.mark.parametrize('i, left, right', [(0, 0, 0), (10, 10, 0), (50, 50, 0), (75, 50, 25), (100, 50, 50)])
def test_bar(i, left, right):
    expected = f"|{'=' * left}{'_' * (50 - left)}{i:6.2f}%{'=' * right}{'_' * (50 - right)}|"
    assert bar(i, 100) == expected


def test_p_step_and_prefix():
    assert bar(1, 1, p_step=10, print_prefix='load') == 'load: |=====100.00%=====|'


def test_empty_loop_counts_as_done():
    assert bar(0, 0, p_step=10) == '|=====100.00%=====|'


def test_times(monkeypatch):
    now = [100.]
    monkeypatch.setattr(hhbar.time, 'monotonic', lambda: now[0])
    out = []
    timed = hhbar.ProgressBar()
    now[0] += 5
    for mode in ['elapsed', 'remaining']:
        timed(1, 4, mode=mode, printf=out.append, p_step=50)
    assert out == ['|=0:00:05.0 / 0:00:20.0_|', '|=-0:00:15.0_|']


def test_unknown_mode():
    with pytest.raises(ValueError):
        bar(1, 2, mode='nope')


def test_tprint_blanks_leftovers():
    out = io.StringIO()
    hhbar.tprint('long line', file=out)
    hhbar.tprint('short', file=out)
    assert out.getvalue().endswith('\rshort    ')


def test_persist():
    out = io.StringIO()
    hhbar.progressbar(2, 2, persist=True, file=out)
    assert out.getvalue().endswith('|\n')
