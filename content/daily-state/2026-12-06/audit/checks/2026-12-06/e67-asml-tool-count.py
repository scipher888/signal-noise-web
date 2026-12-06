import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-asml-tool-count', 'artifact': 'episode', 'type': 'number', 'story': 'Chip export controls', 'quote': 'China holds only six advanced ASML lithography tools'}


def check(ctx):
    return ctx.require('ramez', r'China.*only (?:six|6)\b.*advanced ASML lithography tools', note='The snapshot provides no inventory or definition of advanced tools.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
