import inspect
import pathlib

import pytest

import hhbar

PAGE = (pathlib.Path(__file__).parents[1] / 'docs' / 'index.html').read_text(encoding='utf-8')


@pytest.mark.parametrize('func', [hhbar.tprint, hhbar.ProgressBar.__call__])
def test_every_parameter_is_documented(func):
    for name, param in inspect.signature(func).parameters.items():
        if name == 'self':
            continue
        prefix = {param.VAR_POSITIONAL: '*', param.VAR_KEYWORD: '**'}.get(param.kind, '')
        assert f'<td><code>{prefix}{name}</code></td>' in PAGE
