import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-deepseek-company-scores', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepSeek Flash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported release changelog and benchmark scores')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:DeepSeek reports|DeepSeek.s (?:own|headline|reported) scores|company-reported (?:scores|benchmarks)|DeepSeek.s changelog reports)') else ctx.fail('framing', q, 'Identify headline scores as DeepSeek’s own measurements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
