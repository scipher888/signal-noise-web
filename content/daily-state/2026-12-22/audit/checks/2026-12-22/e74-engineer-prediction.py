import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-engineer-prediction', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'Matching GPT-Ada on GDPx will pull pragmatic engineers back for hard coding jobs'}


def check(ctx):
    return ctx.need('semianalysis_', ctx.find('semianalysis_', r'33\.7% on GDPx, level with GPT-Ada at 33\.6%'), 'The leaderboard does not establish future adoption or retention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
