import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-backlash-sequence', 'artifact': 'episode', 'type': 'comparison', 'story': 'No Claude license', 'quote': "The backlash followed Anthropic's December eighteenth Claude Opus rules"}


def check(ctx):
    return ctx.require('ant', r'The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release', r'the move sparked swift anger')


if __name__ == '__main__':
    run_cli(CLAIM, check)
