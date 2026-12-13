import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-proof-claims', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI math manuscripts', 'quote': "claiming proofs of major conjectures including the Extended Riemann Hypothesis and Schanuel's conjecture"}


def check(ctx):
    return ctx.require('luminabench', r'OpenAI just silently dropped full proofs and Lean 4 files', r'The drop covers the Extended Riemann Hypothesis.*Schanuel.s conjecture', note='Supports the reported proof claims, not proof validity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
