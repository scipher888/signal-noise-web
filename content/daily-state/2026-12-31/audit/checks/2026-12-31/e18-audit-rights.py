import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-audit-rights', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Anthropic gained audit rights'}


def check(ctx):
    return ctx.require('spacex', r'Anthropic now has the right to audit how SpaceX uses its models, according to the report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
