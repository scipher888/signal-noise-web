import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-history', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent memory', 'quote': 'Moving state out of the prompt stops models from choking on their own history'}


def check(ctx):
    return ctx.need('bottega', ctx.find('bottega', r'pi spent 569 minutes summarizing'), 'One workload is not a general causal demonstration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
