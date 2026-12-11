import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-own-assessment', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': "Anthropic's Risk Report update is the company's own assessment of unreleased systems"}


def check(ctx):
    return ctx.require('anthropic', r'Today, we’re publishing two updates to that report to reflect how our newest internal models have changed our assessment')


if __name__ == '__main__':
    run_cli(CLAIM, check)
