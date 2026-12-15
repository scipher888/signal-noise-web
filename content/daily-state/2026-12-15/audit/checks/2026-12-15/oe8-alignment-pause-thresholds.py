import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-alignment-pause-thresholds', 'artifact': 'episode', 'type': 'objection', 'story': 'Human Understanding', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'concrete pause thresholds remain open questions')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:pause thresholds.{0,50}(?:open|unresolved|undefined|not yet)|lacks.{0,60}pause thresholds|without concrete pause thresholds|no (?:concrete )?pause thresholds)') else ctx.fail('framing', q, 'Disclose that concrete pause thresholds remain unresolved.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
