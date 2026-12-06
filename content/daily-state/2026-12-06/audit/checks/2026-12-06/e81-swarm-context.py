import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-swarm-context', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Technical bottlenecks', 'quote': 'agent swarms still lose context and stumble without human management'}


def check(ctx):
    q = ctx.find('runaway', r'Technical challenges include advancing.*hierarchical planning')
    return ctx.need('runaway', q, 'A general planning and memory discussion does not establish current swarm behavior without management.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
