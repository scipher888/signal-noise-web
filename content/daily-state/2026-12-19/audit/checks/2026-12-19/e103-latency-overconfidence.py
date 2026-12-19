import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-latency-overconfidence', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Live-1.2', 'quote': 'The catch is latency versus overconfidence'}


def check(ctx):
    return ctx.need(None, None, 'Editorial characterization of a trade-off.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
