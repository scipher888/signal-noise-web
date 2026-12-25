import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e152-unverified-plagiarism', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'even setting aside unverified plagiarism rumors'}


def check(ctx):
    return ctx.require('amy787', r'Anthropic steals Chinese researchers unpublished report', r'Unverified third-party allegation on X')


if __name__ == '__main__':
    run_cli(CLAIM, check)
