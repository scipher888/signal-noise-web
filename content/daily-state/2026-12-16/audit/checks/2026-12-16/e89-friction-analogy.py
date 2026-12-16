import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-friction-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Adaptive exploits', 'quote': 'that natural friction disappears, much like automated scanners ended security through obscurity'}


def check(ctx):
    q = ctx.find('dynamic', r'Some vulnerabilities that security teams considered too difficult to exploit may now be reliably exploitable with AI')
    return ctx.fail('dynamic', q, 'The source describes a conditional change for some vulnerabilities, not disappearance of friction.') if q else ctx.need('dynamic', None, 'Review the analogy and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
