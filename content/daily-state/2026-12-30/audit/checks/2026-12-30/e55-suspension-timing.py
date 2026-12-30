import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-suspension-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'minutes after adding two staffers'}


def check(ctx):
    return ctx.require('anthropic2', r'On the 27th they added two employees', r'About ten minutes later Anthropic suspended the entire company.s account')


if __name__ == '__main__':
    run_cli(CLAIM, check)
