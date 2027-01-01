import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-privacy-staff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'expanding privacy staffing'}


def check(ctx):
    return ctx.require('anthropicai', r'increasing our staffing and infrastructure investments in this area')


if __name__ == '__main__':
    run_cli(CLAIM, check)
