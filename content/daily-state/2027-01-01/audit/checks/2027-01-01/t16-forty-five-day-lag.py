import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-forty-five-day-lag', 'artifact': 'takeaways', 'type': 'number', 'story': 'Grok 5 beta', 'quote': 'a 45-day lag behind Neon'}


def check(ctx):
    return ctx.require('natolambert', r'45 days behind neon on AA', note='Limited to Lambert’s reading of Artificial Analysis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
