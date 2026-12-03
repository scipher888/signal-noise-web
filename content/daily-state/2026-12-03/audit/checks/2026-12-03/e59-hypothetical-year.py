import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-hypothetical-year', 'artifact': 'episode', 'type': 'number', 'story': 'Capability debate', 'quote': 'in 2027'}


def check(ctx):
    q = ctx.find('dwarkesh_sp', r'What if, in \d{4}, by the time a publicly deployed model')
    if not q:
        return ctx.need('dwarkesh_sp', None, 'No year found for the hypothetical.')
    return ctx.ok('dwarkesh_sp', q) if re.search(r'What if, in 2027,', q, re.I) else ctx.fail('dwarkesh_sp', q, 'The hypothetical names a different year.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
