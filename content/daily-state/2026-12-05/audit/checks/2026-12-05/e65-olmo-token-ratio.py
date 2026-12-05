import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-olmo-token-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'FLUNG 8B', 'quote': 'trained on six times more data'}


def check(ctx):
    a = ctx.find('bfl', r'OLMo 3 7B6\s*[\d.]+T\s*1(?=92\.6)')
    b = ctx.find('bfl', r'FLUNG 8B \(64 steps\) / \+ES\s*[\d.]+T\s*2/4\.8')
    if not (a and b):
        return ctx.need('bfl', a or b, 'Cannot recover both training token budgets from the table.')
    x = float(re.search(r'OLMo 3 7B6\s*([\d.]+)T', a, re.I).group(1))
    y = float(re.search(r'\+ES\s*([\d.]+)T', b, re.I).group(1))
    return ctx.ok('bfl', a, f'{x:g}T versus {y:g}T estimated tokens seen during training rounds to six times as many.') if y > 0 and 5.5 <= x/y < 6.5 else ctx.fail('bfl', a, f'{x:g}T versus {y:g}T does not round to six times as many.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
