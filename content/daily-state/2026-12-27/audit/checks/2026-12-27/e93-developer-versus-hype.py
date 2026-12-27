import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-developer-versus-hype', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia strategy', 'quote': 'the developer nuance wins cleanly over the BlackBerry hype on X'}


def check(ctx):
    return ctx.need('blackmambamilli', ctx.find('blackmambamilli', r'next BlackBerry'), 'Which interpretation wins is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
