import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-frontier-rsi-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': 'Latent Space asking whether FrontierRSI hinges on tasks Claude refused'}


def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 takes #1 on FrontierRSI', r'Would it still win if we dropped the four tasks Claude refused\?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
