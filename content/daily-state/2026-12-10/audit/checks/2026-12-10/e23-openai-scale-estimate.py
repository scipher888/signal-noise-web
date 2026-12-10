import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-openai-scale-estimate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Electricity at scale', 'quote': 'OpenAI estimates a billion queries with that mix would use under three percent of what televisions in United States homes consume in one day'}


def check(ctx):
    return ctx.require('openai', r'A hypothetical one billion queries, with the same mix as our study, would use less than 3% of the electricity that TVs in U\.S\. homes use on an average day')


if __name__ == '__main__':
    run_cli(CLAIM, check)
