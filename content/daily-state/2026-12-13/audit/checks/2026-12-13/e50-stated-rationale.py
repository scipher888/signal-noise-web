import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-stated-rationale', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'as a response to foreign cyberattacks'}


def check(ctx):
    return ctx.require('impidev', r'Their press release presented it as a response to Chinese hackers using AI', note='Stated rationale.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
