import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-slowed-capabilities', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'Altman said OpenAI has substantially slowed capability gains for safety'}


def check(ctx):
    return ctx.require('sama', r'we have substantially slowed the rate of our capability improvement to focus on safety and security')


if __name__ == '__main__':
    run_cli(CLAIM, check)
