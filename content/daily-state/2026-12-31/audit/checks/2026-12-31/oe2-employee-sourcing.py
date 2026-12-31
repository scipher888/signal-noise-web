import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-employee-sourcing', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok distillation', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'citing current and former employees')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:citing|based on|spoke (?:with|to)|according to) current and former (?:employees|staff)') else ctx.fail('framing', q, 'Disclose the Times’ current and former employee sourcing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
