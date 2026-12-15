import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-inference-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Skydive', 'quote': 'inference costs historically fall fast once an interaction model proves right'}


def check(ctx):
    return ctx.need(None, None, 'No historical cost series or causal evidence is provided.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
