import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-expansion-not-layoffs', 'artifact': 'episode', 'type': 'number', 'story': 'AI and Expansion', 'quote': 'over half of AI uses paid off through expansion rather than layoffs'}


def check(ctx):
    q = ctx.find('mollick', r'over half of the uses of AI they heard about paid off as more output')
    if q:
        return ctx.fail('mollick', q, 'The fraction is for reported uses yielding more output, not all uses or a measured expansion-versus-layoffs split.')
    return ctx.need('mollick', None, 'Verify the fraction, denominator, and outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
