import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-open-science-team', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Mistral Discovery', 'quote': 'open-science team'}


def check(ctx):
    return ctx.require('mistral', r'Mistral Discovery: Open Science Research Team')


if __name__ == '__main__':
    run_cli(CLAIM, check)
