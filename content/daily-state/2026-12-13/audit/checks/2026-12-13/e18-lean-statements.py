import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-lean-statements', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'sharing formal Lean problem statements without releasing the proofs'}


def check(ctx):
    q = ctx.find('hn', r'Levent Alpöge announced.*sharing their formal problem statements in Lean')
    r = ctx.find('luminabench', r'an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs')
    if q and r:
        return ctx.ok('hn', q, 'The external account separately says the announcement did not include proofs: ' + r)
    return ctx.need('hn', q, 'Need both the Lean format and the no-proofs qualification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
