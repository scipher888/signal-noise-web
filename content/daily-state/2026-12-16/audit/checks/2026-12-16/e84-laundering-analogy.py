import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-laundering-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Moscow recruitment', 'quote': 'much like money laundering mimics routine deposits until banks link flows across accounts'}


def check(ctx):
    return ctx.need(None, None, 'Analogy and banking premise require human review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
