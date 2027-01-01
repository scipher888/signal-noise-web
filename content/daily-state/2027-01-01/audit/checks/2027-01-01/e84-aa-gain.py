import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-aa-gain', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'a twenty-five-point leap on Artificial Analysis to sixty'}


def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60 on the Artificial Analysis Intelligence Index', r'Grok 5 moves up 25 points on the Intelligence Index from Grok 4\.7')


if __name__ == '__main__':
    run_cli(CLAIM, check)
