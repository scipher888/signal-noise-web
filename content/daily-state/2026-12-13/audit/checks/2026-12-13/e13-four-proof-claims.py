import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-four-proof-claims', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': "the release claims proofs of the Extended Riemann Hypothesis, the abc conjecture, Vojta's conjecture, and Schanuel's conjecture on numbers like pi and e"}


def check(ctx):
    return ctx.require('luminabench', r'The drop covers the Extended Riemann Hypothesis.*alongside the abc conjecture, Vojta.s conjecture, and Schanuel.s conjecture', r'Schanuel.s conjecture.*(?:π|\bpi\b).*\be\b', note='The list alone does not establish how the release connects Schanuel to pi and e.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
