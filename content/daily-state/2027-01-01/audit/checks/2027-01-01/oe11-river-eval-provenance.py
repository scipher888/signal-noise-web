import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-river-eval-provenance', 'artifact': 'episode', 'type': 'objection', 'story': 'River one', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'base-to-base evals are company-reported')
    if not ctx.art_has(r'\bRiver(?: AI)? (?:reports|claims|says)\b[^.!?]{0,160}\b(?:beats|outperforms|benchmark\w*)\b|\bcompany[- ]reported (?:base-to-base )?(?:benchmarks|evals|evaluations)\b'):
        return ctx.fail('framing', q, 'Distinguish River’s benchmark results from independent testing.')
    return ctx.ok('framing', q, 'River’s evaluation claims are attributed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
