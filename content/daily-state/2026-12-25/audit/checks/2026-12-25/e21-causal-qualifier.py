import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-causal-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'likely causal'}


def check(ctx):
    q = ctx.find('kimmonismus', r'potentially diagnostic genetic variant')
    return ctx.fail('kimmonismus', q, 'The post does not make this stronger causal assessment.') if q else ctx.need('kimmonismus', None, 'Need the attributed qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
