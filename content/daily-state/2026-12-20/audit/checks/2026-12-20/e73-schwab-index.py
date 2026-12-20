import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-schwab-index', 'artifact': 'episode', 'type': 'attribution', 'story': 'API costs and quotas', 'quote': 'a December 15th analysis by Lukas Schwab using Artificial Analysis Intelligence Index data'}


def check(ctx):
    return ctx.require('framing', r'Lukas Schwab.*Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
