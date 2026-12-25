import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-copying-allegation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "alleging Anthropic copied an unpublished Chinese report and left the researchers' names inside"}


def check(ctx):
    return ctx.require('amy787', r'Anthropic steals Chinese researchers unpublished report', r'Claude even leaves the Chinese researchers names on the report', r'Unverified third-party allegation on X', note='Supports attribution of the allegation only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
