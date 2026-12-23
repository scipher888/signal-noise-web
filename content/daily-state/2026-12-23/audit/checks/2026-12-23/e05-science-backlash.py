import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-science-backlash', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'Anthropic showcasing Claude physics research amid patent and contract-cancellation backlash'}


def check(ctx):
    return ctx.require('framing', r'Anthropic pitches Claude dark-matter science amid biology patent and cancellation backlash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
