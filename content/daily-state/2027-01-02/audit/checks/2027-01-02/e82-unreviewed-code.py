import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-unreviewed-code', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': "unreviewed AI-written code may explain Anthropic's telemetry leaks"}


def check(ctx):
    return ctx.require('simonw', r'The open question for me is whether this is a case of Anthropic.s software factory making design decisions and shipping features that had not been critically reviewed', note='Supports a hypothesis, not an established cause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
