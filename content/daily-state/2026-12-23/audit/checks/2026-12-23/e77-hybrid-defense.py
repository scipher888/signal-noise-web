import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-hybrid-defense', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'Combining rule-based code and Open Source Insights with selective AI reasoning'}


def check(ctx):
    return ctx.require('deepmind', r'Pairing rule-based code and Google tools like Open Source Insights with selective AI reasoning')


if __name__ == '__main__':
    run_cli(CLAIM, check)
