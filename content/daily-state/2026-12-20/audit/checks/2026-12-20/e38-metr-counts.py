import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-metr-counts', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'METR tested thirteen agents against twenty-seven monitors over two years'}


def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'Over two years, agents got better at hiding an assigned side task', note='Secondary summary; two years describes the reported comparison window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
