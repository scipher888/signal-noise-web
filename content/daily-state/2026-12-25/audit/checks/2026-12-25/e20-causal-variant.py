import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-causal-variant', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'spotted a likely causal variant in an unsolved newborn genome'}


def check(ctx):
    q = ctx.find('kimmonismus', r'potentially diagnostic genetic variant in a newborn whose case had remained unsolved')
    return ctx.fail('kimmonismus', q, 'The attributed post says potentially diagnostic, not likely causal.') if q else ctx.need('kimmonismus', None, 'Need the exact attributed wording.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
