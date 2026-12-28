import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-elite-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Graczyk oversight clash', 'quote': 'the elite in control need not be human'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'The elite who are in control do not need to be human'), 'The source verifies the wording, not the merits of the position.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
