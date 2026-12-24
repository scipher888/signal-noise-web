import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-shadow-company', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR audit', 'quote': 'human employees coordinate an agent shadow company roughly ten times larger'}


def check(ctx):
    return ctx.require('metr', r'company of thousands of humans.*wrangle a 10x larger .shadow company. of AI agents', note='Shlegeris quotes Sam Marks for the estimate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
