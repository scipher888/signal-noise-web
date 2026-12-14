import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-launch-interval', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': "two days after GPT-6.3 Astra's launch"}


def check(ctx):
    return ctx.require('framing', r'(?:two|2) days after GPT[-‑]6\.3 Astra.s launch', note='The release snapshot says “today” without the calendar date needed to compute the interval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
