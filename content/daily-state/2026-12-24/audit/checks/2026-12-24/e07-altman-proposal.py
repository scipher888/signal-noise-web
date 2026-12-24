import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-altman-proposal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'OpenAI CEO Sam Altman proposed a federal AI agency on X'}


def check(ctx):
    return ctx.require('sama', r'we are proposing a federal agency', r'OpenAI CEO')


if __name__ == '__main__':
    run_cli(CLAIM, check)
