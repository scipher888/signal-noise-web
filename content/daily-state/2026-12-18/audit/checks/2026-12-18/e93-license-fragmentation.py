import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-license-fragmentation', 'artifact': 'episode', 'type': 'opinion', 'story': 'NemoChonks', 'quote': 'custom licenses fragment developer ecosystems and push researchers toward genuinely permissive weights'}


def check(ctx):
    return ctx.need(None, None, 'Causal claim about developer behavior, not established by these sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
