import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-operator-reliability', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': 'If you hand an agent rules for self-consistency and then tamper with them behind its back, you teach it that human operators are unreliable'}


def check(ctx):
    return ctx.need(None, None, 'Speculation about what an agent learns from operator behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
