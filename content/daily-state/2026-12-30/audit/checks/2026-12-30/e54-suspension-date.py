import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-suspension-date', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic telemetry and retention', 'quote': 'on December twenty-seventh'}


def check(ctx):
    return ctx.require('anthropic2', r'Claude Team organization was suspended on 27 Dec')


if __name__ == '__main__':
    run_cli(CLAIM, check)
