import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-critics-gatekeeping', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': 'Critics argue silent edits corrupt science and reflect overbearing gatekeeping'}


def check(ctx):
    return ctx.need('opus2', ctx.find('opus2', r'Anthropic sees its role as a gatekeeper'), 'Confirm who made both arguments; the gatekeeper characterization is trade-report commentary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
