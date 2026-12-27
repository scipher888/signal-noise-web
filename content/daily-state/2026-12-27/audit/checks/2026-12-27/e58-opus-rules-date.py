import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-opus-rules-date', 'artifact': 'episode', 'type': 'number', 'story': 'No Claude license', 'quote': "Anthropic's December eighteenth Claude Opus rules"}


def check(ctx):
    return ctx.require('ant', r'on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release')


if __name__ == '__main__':
    run_cli(CLAIM, check)
