import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-brundage-pause', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Miles Brundage questioned keeping top multipliers in-house without an internal pause'}


def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage:.*pausing AI R(?:&amp;|&)D', r'top-Claude-generated compute multipliers only goes to Ant itself')


if __name__ == '__main__':
    run_cli(CLAIM, check)
