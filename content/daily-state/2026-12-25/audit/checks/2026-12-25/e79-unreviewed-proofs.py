import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-unreviewed-proofs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'unreviewed proofs'}


def check(ctx):
    return ctx.require('anthropic', r'The proofs ship with Lean files intended to be machine-checked', r'None have been peer reviewed', note='The source describes proof claims without peer review, not verified proofs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
