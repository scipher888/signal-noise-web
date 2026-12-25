import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-partner-methods', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini medical benchmarks', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preprint case-study section detailing both capability signals and methodological limitations')
    return ctx.ok('framing', q) if ctx.art_has(r'exploratory (?:partner )?(?:pilots|case studies)|offline (?:partner )?(?:pilots|evaluations|tests)|lacked clean (?:control orders|negative controls)|not a formal clinical safety evaluation') else ctx.fail('framing', q, 'Audit errors alone do not describe a methodological limitation of the partner studies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
