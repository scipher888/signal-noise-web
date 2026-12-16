import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-filtering', 'artifact': 'episode', 'type': 'opinion', 'story': 'Moscow recruitment', 'quote': 'You cannot prompt-filter your way out of dual-use software'}


def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'each one can seem innocuous on its own'), 'A case study does not establish a universal limit on filtering.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
