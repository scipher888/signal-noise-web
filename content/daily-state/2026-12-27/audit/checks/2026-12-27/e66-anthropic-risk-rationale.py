import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-anthropic-risk-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'Anthropic says its limits curb proliferation risk'}


def check(ctx):
    return ctx.require('ant', r'Anthropic said the limits help lower safety risks from fast AI growth and wider spread')


if __name__ == '__main__':
    run_cli(CLAIM, check)
