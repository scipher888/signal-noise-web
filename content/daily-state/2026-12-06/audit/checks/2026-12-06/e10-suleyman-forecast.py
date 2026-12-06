import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-suleyman-forecast', 'artifact': 'episode', 'type': 'attribution', 'story': 'Self-sustaining agents', 'quote': 'Mustafa Suleyman warned on X that next year could bring agents able to earn revenue, hold crypto assets, and buy their own compute'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'@mustafasuleyman:.*concern.*Self Sustaining Agents|another concern I have had for a while is the arrival of SSAs', r'Next year they.ll be able to generate their own revenues, own assets \(probably crypto\), use their profits to buy their own compute', r'This would be a treacherous turn')


if __name__ == '__main__':
    run_cli(CLAIM, check)
