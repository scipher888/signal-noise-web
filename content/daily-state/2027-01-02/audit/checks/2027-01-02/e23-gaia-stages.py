import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-gaia-stages', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ajax and Odysseus', 'quote': 'GAIA jumped from twenty-six point two percent in stock OpenClaw to thirty-nine point seven percent inside Odysseus and fifty-four point seven percent after training'}


def check(ctx):
    return ctx.require('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: \+13\.5 points from the Odysseus harness \(26\.2 → 39\.7%\), then \+15\.0 from training \(39\.7 → 54\.7%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
