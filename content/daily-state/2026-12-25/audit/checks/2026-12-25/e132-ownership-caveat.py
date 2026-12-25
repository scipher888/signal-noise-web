import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-ownership-caveat', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'an unsupported claim, uncorroborated by Vector Wire'}


def check(ctx):
    return ctx.require('three_cube', r'unsupported assertion.*Nvidia owns HuggingFace.*not corroborated by the primary report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
