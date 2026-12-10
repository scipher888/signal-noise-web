import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-heavy-jobs-mean', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI resource use', 'quote': 'heavy jobs pull average electricity to 2.9 watt-hours'}


def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
