import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-deepmind-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind oversight agent', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Gray Swan AI testing.*independent replication not established')
    return ctx.ok('framing', q) if ctx.art_has(r'limited independent validation|independent replication (?:is )?not established|not (?:yet )?independently replicated') else ctx.fail('framing', q, 'State the limits of independent validation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
