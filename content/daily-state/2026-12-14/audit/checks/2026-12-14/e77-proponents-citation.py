import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-proponents-citation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': "Proponents also cite Jim Woodcock's arXiv audit"}


def check(ctx):
    return ctx.require('mtslive', r'(?:Strogatz|proponents).*cites?.*(?:Jim )?Woodcock')


if __name__ == '__main__':
    run_cli(CLAIM, check)
