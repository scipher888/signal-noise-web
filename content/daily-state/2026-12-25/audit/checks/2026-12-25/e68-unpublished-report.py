import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-unpublished-report', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'an unpublished Chinese report'}


def check(ctx):
    return ctx.require('amy787', r'Chinese researchers unpublished report', note='Unverified allegation, not a verified description of a document.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
