import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-graylin-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI geopolitics', 'quote': 'Asia Society fellow Alvin Wang Graylin'}


def check(ctx):
    return ctx.require('us', r'Alvin Wang Graylin told Clash Report', r'introduced as a senior fellow at the Asia Society Policy Institute.s Center for China Analysis')


if __name__ == '__main__':
    run_cli(CLAIM, check)
