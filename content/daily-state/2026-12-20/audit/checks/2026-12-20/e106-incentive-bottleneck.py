import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-incentive-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Safety departures', 'quote': 'the bottleneck is incentive pressure, not missing policy memos'}


def check(ctx):
    return ctx.need('safety', ctx.find('safety', r'commercial incentives being the primary driver of development'), 'This does not establish a comparative causal diagnosis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
