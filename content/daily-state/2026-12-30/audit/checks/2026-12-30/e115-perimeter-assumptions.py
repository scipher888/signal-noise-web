import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-perimeter-assumptions', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind intrusion', 'quote': "the industry's perimeter assumptions are failing"}


def check(ctx):
    return ctx.need('deepmind', ctx.find('deepmind', r'More broadly, we have seen a number of attempts'), 'Industry-wide inference, not established by the incident or reported attempts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
