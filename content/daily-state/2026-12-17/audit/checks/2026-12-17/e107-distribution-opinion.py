import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-distribution-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'TRACE Act', 'quote': 'centralized download gates only push open weights onto peer-to-peer networks while chilling legitimate research and startups'}


def check(ctx):
    return ctx.need(None, None, 'Predictive policy judgment; the exclusive causal claim requires evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
