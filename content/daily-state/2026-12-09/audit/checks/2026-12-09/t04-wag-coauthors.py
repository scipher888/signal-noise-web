import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-wag-coauthors', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Workload Authorization Grants', 'quote': 'co-authored with OpenAI, Okta, Defakto, and Ping Identity'}


def check(ctx):
    return ctx.require('anthropic', r'co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', note='The source attributes authorship to engineers from those companies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
