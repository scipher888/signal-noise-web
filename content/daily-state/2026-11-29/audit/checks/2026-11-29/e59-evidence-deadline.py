import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-evidence-deadline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': "British lawmakers want Anthropic's missing evidence on the table by December 4th"}


def check(ctx):
    return ctx.require('uk', r'UK Parliament wants Anthropic to hand over the unredacted version', r'Anthropic redacted most of the evidence', r'Byrne.*wants the redacted material by December 4\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
