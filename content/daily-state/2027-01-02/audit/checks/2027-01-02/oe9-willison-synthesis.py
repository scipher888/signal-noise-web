import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-willison-synthesis', 'artifact': 'episode', 'type': 'objection', 'story': 'Willison review', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-synthesized retrospective')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Simon )?Willison.{0,45}(?:review|retrospective|synthesis)') else ctx.fail('framing', q, 'Present the retrospective as Willison’s synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
