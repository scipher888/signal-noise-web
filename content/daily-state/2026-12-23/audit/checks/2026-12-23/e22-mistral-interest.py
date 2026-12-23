import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-mistral-interest', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Mistral Discovery', 'quote': 'the announcement comes from Mistral promoting its own lineup'}


def check(ctx):
    return ctx.require('mistralai', r'Official Mistral AI corporate account announcing its own Mistral Discovery team and open-weight models; interested party')


if __name__ == '__main__':
    run_cli(CLAIM, check)
