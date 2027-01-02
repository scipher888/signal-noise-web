import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-enterprise', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'business or API workloads fall under separate enterprise terms'}


def check(ctx):
    return ctx.require('grok5', r'Our Enterprise Terms of Service govern the use of our Services for developers and businesses, including SpaceXSI APIs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
