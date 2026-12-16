import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-capability-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent scaling', 'quote': 'capability scores rose over twice as fast as trend'}


def check(ctx):
    return ctx.require('anthropic', r'On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before', r'The AECI trend is fitted from January 2024 to October 2025')


if __name__ == '__main__':
    run_cli(CLAIM, check)
