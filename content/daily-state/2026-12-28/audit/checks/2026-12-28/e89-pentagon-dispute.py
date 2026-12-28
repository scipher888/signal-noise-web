import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-pentagon-dispute', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'a past Pentagon dispute over mass surveillance and autonomous targeting'}


def check(ctx):
    return ctx.require('anthropic2', r'Pentagon.*a fight over mass domestic surveillance and fully autonomous weapons', r'drawing the line at letting the AI pick and engage targets on its own')


if __name__ == '__main__':
    run_cli(CLAIM, check)
