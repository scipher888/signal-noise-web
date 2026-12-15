import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-interface-verdict', 'artifact': 'episode', 'type': 'opinion', 'story': 'Skydive', 'quote': 'the enthusiasts win on interface design'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about interface design.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
