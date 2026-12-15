import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-osworld-time', 'artifact': 'episode', 'type': 'comparison', 'story': 'Skydive', 'quote': 'cutting OSWorld 2.1 task times from eleven minutes to about two minutes'}


def check(ctx):
    return ctx.require('openai', r'we evaluated it on OSWorld 2\.1', r'Skydive takes around 2 minutes per task compared to 11 minutes before')


if __name__ == '__main__':
    run_cli(CLAIM, check)
