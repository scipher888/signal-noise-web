import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-redacting-party', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'the parts of an AI safety audit it blacked out from public view'}


def check(ctx):
    return ctx.require('uk', r'METR, an AI safety organization.*Anthropic cut major parts of the report before publication')


if __name__ == '__main__':
    run_cli(CLAIM, check)
