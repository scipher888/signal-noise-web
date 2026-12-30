import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-one-essay-overreach', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude constitution', 'quote': "the claim that one outside essay rewrote Claude's ethics overreaches"}


def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'How Navon.s views influenced Claude is not publicly known'), 'Editorial assessment of a causal claim the snapshot does not establish.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
