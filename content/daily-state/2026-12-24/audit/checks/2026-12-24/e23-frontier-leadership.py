import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-frontier-leadership', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal AI agency', 'quote': "Altman's post is a frontier lab leadership statement"}


def check(ctx):
    return ctx.require('sama', r'OpenAI CEO; self-interested frontier lab leadership statement')


if __name__ == '__main__':
    run_cli(CLAIM, check)
