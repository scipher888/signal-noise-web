import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-nine-hundred-proofs', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'nine-hundred-page proofs'}


def check(ctx):
    return ctx.support_or_contradict('haleeeemahh', r'\b900[- ]PAGE PROOFS\b', r'an 896-PAGE PROOF', 'The source reports one 896-page manuscript, not multiple 900-page proofs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
