import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe03-math-partial-lean', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'partial Lean formalizations')
    if not ctx.art_has(r'partial Lean|not all[^.!?]*Lean|(?:42\s*(?:%|percent)|forty[- ]two percent)[^.!?]*Lean'):
        return ctx.fail('framing', q, 'State that Lean coverage is partial.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
