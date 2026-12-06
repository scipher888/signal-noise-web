import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-kokotajlo-next-year', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI timelines', 'quote': 'possibly next year'}


def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*rapid takeoff.*(?:possibly next year|as early as next year)', note='Suleyman’s separate next-year forecast is not evidence for Kokotajlo’s timing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
