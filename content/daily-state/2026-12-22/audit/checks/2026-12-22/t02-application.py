import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-application', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI Voyager', 'quote': 'application-based'}


def check(ctx):
    return ctx.require('openai', r'Register your interest', r'grant access to partners on specific use cases')


if __name__ == '__main__':
    run_cli(CLAIM, check)
