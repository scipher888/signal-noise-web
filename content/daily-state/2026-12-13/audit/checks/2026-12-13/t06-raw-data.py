import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-raw-data', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI math manuscripts', 'quote': 'OpenAI calls them raw research data'}


def check(ctx):
    return ctx.require('openai2', r'In our view, these manuscripts are best understood as a form of raw research data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
