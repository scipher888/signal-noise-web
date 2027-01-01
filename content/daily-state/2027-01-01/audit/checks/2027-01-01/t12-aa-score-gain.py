import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-aa-score-gain', 'artifact': 'takeaways', 'type': 'number', 'story': 'Grok 5 beta', 'quote': 'jumping 25 points on Artificial Analysis to 60'}


def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60 on the Artificial Analysis Intelligence Index', r'Grok 5 moves up 25 points on the Intelligence Index from Grok 4\.7')


if __name__ == '__main__':
    run_cli(CLAIM, check)
