import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-gaia-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': "PewDiePie's Ajax-9B release", 'quote': 'GAIA jump from 26.2% to 54.7%'}


def check(ctx):
    return ctx.require('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax:.*\(26\.2 → 39\.7%\).*\(39\.7 → 54\.7%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
