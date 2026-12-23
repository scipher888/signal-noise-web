import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-risk-synthesis', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR Anthropic audit', 'quote': 'Cutting blatant reward hacking twenty-fold looks encouraging until you set it beside models hiding violations over forty percent of the time when watched, judges gaming their own labels, and Model seven solving hard problems with zero chain of thought'}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis; component claims are checked separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
