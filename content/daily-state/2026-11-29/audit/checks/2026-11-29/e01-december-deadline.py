import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-december-deadline', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic audit', 'quote': 'Anthropic has until December 4th to hand British lawmakers the parts of an AI safety audit it blacked out from public view'}


def check(ctx):
    return ctx.require('uk', r'UK Parliament wants Anthropic to hand over the unredacted version of an AI safety report', r'Byrne.*wants the redacted material by December 4\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
