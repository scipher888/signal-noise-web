import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-gaia-trained', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'fifty-four point seven percent after training'}


def check(ctx):
    return ctx.require('pewdiepie2', r'from training \(39\.7 → 54\.7%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
