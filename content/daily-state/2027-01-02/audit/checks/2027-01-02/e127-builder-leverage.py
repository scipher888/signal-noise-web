import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-builder-leverage', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review commentary', 'quote': 'individual builders now wield leverage that used to require whole organizations'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'Coding agents let me take on more ambitious projects'), 'A personal example does not establish the comparison with whole organizations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
