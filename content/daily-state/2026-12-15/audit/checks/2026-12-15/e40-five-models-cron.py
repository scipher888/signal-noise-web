import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-five-models-cron', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'five frontier models woke from an identical seven-month time-capsule cron'}


def check(ctx):
    return ctx.require('silent', r'I ran five frontier models', r'one-shot time-capsule cron scheduled seven months earlier', r'All 21 runs started from the exact same one-shot cron trigger')


if __name__ == '__main__':
    run_cli(CLAIM, check)
