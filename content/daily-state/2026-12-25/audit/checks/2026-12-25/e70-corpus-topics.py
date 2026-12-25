import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-corpus-topics', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "AI Weekly noted the corpus pairs Lean proof files for open problems like the Aaronson-Ambainis conjecture, a Kolmogorov circuit lower bound, and graph isomorphism with analyses of Bitcoin's post-quantum proposal and Zcash's Tachyon redesign"}


def check(ctx):
    return ctx.require('anthropic', r'claimed proof of the Aaronson-Ambainis conjecture', r'superlinear circuit lower bound that disproves a Kolmogorov conjecture', r'A third claims graph isomorphism', r'The proofs ship with Lean files intended to be machine-checked', r'review of a proposed Bitcoin upgrade', r'Zcash.s proposed Tachyon redesign', r'Two notes examine post-quantum upgrades', note='Checks coverage of topics, not correctness of the claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
