import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-verbose-slop', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'admitting internal struggles with verbose model slop'}


def check(ctx):
    return ctx.require('openai22', r'Internally we are already struggling with models producing verbose, slop writing and artifacts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
