import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-second-tool', 'artifact': 'episode', 'type': 'number', 'story': 'Closed AI harnesses', 'quote': 'a second device-tracking tool called Glistening Summit'}


def check(ctx):
    return ctx.support_or_contradict('closed', r'Glistening Summit.*confirmed to collect device information', r'Glistening Summit.*also appeared to collect device information', 'A second removal is reported, but the second tool’s data collection is qualified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
