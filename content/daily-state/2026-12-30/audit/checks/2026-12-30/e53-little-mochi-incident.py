import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-little-mochi-incident', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'Gilbert also cited Little Mochi Scrubs having its Team account suspended on December twenty-seventh minutes after adding two staffers with a same-day final appeal denial'}


def check(ctx):
    return ctx.require('anthropic2', r'Little Mochi Scrubs paid Anthropic.*for a Claude Team account', r'On the 27th they added two employees', r'About ten minutes later Anthropic suspended the entire company.s account', r'Claude Team organization was suspended on 27 Dec', r'it was rejected the same day as a .final decision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
