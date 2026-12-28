import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-christmas-post', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'his viral Christmas line that the elite in control need not be human'}


def check(ctx):
    return ctx.require('anthropic2', r'on Christmas, Graczyk weighed in', r'The elite who are in control do not need to be human', r'Graczyk.s post climbed to 729,000 views')


if __name__ == '__main__':
    run_cli(CLAIM, check)
