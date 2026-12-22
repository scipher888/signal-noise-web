import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-overall-gdpx', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'SemiAnalysis placed Opus five point six atop the overall GDPx leaderboard at thirty-three point seven percent'}


def check(ctx):
    return ctx.require('semianalysis_', r'launching Claude Opus 5\.6', r'It scores 33\.7% on GDPx, level with GPT-Ada at 33\.6%, and sits atop the leaderboard')


if __name__ == '__main__':
    run_cli(CLAIM, check)
