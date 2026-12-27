import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-no-gpu-or-timeline-logs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'GPU counts and timelines lack logs'}


def check(ctx):
    return ctx.require('spacex', r'What is not verified: the GPU count, the start date.*the 20-day figure', r'Musk offered no logs or inventory')


if __name__ == '__main__':
    run_cli(CLAIM, check)
