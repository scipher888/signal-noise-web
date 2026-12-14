import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-weekend-math', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math synthesis', 'quote': "weekend coverage of OpenAI's seven hundred forty-eight math manuscripts"}


def check(ctx):
    return ctx.require('framing', r'OfficeChai.*(?:weekend|December 1[23]).*OpenAI.*748.*(?:math )?manuscripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
