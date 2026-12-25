import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-occupytheweb-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'On X, OccupytheWeb praised the strategy alongside an unsupported claim, uncorroborated by Vector Wire, that Nvidia owns HuggingFace'}


def check(ctx):
    return ctx.require('three_cube', r'This is another brilliant strategic move by Jensen', r'post contains an unsupported assertion.*Nvidia owns HuggingFace.*not corroborated by the primary report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
