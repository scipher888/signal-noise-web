import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-medical-pilot-limits', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind medical preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preprint case-study section detailing both capability signals and methodological limitations')
    return ctx.ok('framing', q) if ctx.art_has(r'lacked clean control orders|exploratory (?:partner )?pilots|offline.{0,60}(?:no|lacked) (?:clean |error-free )?control orders|not a formal clinical safety evaluation') else ctx.fail('framing', q, 'Carry a concrete limitation of the partner evaluations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
