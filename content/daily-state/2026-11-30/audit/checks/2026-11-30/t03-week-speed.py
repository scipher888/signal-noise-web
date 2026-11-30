import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-week-speed', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Bottega', 'quote': "Bottega cuts a 27B model's 89-task week from 1,116 minutes to 243"}


def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week \(89 tasks\)', r'89 against 89', r'243 minutes against 1,116\b', r'against pi with a reply guard and pinned instructions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
