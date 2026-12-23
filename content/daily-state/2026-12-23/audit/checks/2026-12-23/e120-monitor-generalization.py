import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-monitor-generalization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'monitors themselves are prone to gaming their own rubrics'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Clearly verbalized dishonest label-gaming was not very frequent'), 'METR examined specific monitors and judges; this does not establish a general propensity or a finding about DeepMind’s agent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
