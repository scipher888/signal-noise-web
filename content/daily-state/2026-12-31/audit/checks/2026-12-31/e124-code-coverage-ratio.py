import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-code-coverage-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': 'a hosted open model sweeps three times the codebase on the same budget'}


def check(ctx):
    q = ctx.find('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')
    return ctx.fail('ramp', q, 'The ratio is for potential vulnerabilities, not the amount of code scanned.') if q else ctx.need('ramp', None, 'No coverage ratio established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
