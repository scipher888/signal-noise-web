import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-single-run', 'artifact': 'episode', 'type': 'objection', 'story': 'Requesty benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'one run per model')
    return ctx.ok('framing', q) if ctx.art_has(r'single[- ]run|one run per model|each (?:model|version) ran once') else ctx.fail('framing', q, 'Disclose one run per model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
