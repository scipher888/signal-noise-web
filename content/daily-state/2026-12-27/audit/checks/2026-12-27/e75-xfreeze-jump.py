import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-xfreeze-jump', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': 'X Freeze hailed a sixty-five percent jump over Grok four point seven'}


def check(ctx):
    return ctx.require('xfreeze', r'@XFreeze:', r'That.s a massive 65% increase in benchmark score over Grok 4\.7')


if __name__ == '__main__':
    run_cli(CLAIM, check)
