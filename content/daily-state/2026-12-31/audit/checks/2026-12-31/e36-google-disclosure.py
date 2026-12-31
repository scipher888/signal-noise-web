import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-google-disclosure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "Google's disclosure of the December twenty-fourth and twenty-fifth intrusion"}


def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th, according to a blog post published by Google')


if __name__ == '__main__':
    run_cli(CLAIM, check)
