import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-risk-list', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'risking unchecked dangerous models, runaway recursive loops, and faster catch-up by China'}


def check(ctx):
    return ctx.require('anthropic', r'help build dangerous models without safeguards', r'Each compute multiplier leads to more capable models, which can themselves help find more multipliers', r'If this loop continues.*without human intervention', r'help authoritarian governments such as China.s close the gap')


if __name__ == '__main__':
    run_cli(CLAIM, check)
