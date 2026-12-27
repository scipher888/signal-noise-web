import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-brundage-shift', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Brundage noted the industry shifted from closeted safetyists to closeted handoverists without another plan'}


def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: The AI industry has gone from having lots of closeted safetyists to having lots of closeted handoverists', r'companies boxed themselves into a corner.*not having another plan')


if __name__ == '__main__':
    run_cli(CLAIM, check)
