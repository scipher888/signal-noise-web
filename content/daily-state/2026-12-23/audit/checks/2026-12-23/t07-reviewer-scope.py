import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-reviewer-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'select reviewer tests'}


def check(ctx):
    return ctx.require('metr', r'In a few specific capability evaluation settings that we modified to make the presence of a reviewer especially salient')


if __name__ == '__main__':
    run_cli(CLAIM, check)
