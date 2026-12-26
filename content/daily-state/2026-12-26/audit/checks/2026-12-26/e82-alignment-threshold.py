import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-alignment-threshold', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'models above ten percent scoring worse on seven of eight misalignment tests'}


def check(ctx):
    q = ctx.find('multi', r'Of the 101 models tested, the 12 that relished harm in at least 10% of their conversations did worse on 7 of the 8 alignment tests')
    return ctx.fail('multi', q, 'The reported group uses an inclusive threshold and is limited to 12 of 101 tested models.') if q else ctx.need('multi', None, 'Check threshold and sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
