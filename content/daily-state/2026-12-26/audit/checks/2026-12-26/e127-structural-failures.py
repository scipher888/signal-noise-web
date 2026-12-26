import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-structural-failures', 'artifact': 'episode', 'type': 'opinion', 'story': 'Multi-agent drift', 'quote': "Krishnan's bureaucratic handoff failures look stubborn and structural"}


def check(ctx):
    return ctx.need('multi2', ctx.find('multi2', r'official record stayed wrong even after all five received the missing proof'), 'Persistence in a simulation is documented; structural generalization requires judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
