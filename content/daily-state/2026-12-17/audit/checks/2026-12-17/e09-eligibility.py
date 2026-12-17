import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-eligibility', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'restricted to vetted critical infrastructure operators, allied governments, and authorized security providers'}


def check(ctx):
    return ctx.require('gemini', r'Access is reserved for approved critical infrastructure operators, allied governments, and authorized red-team and security research providers that meet these additional review standards')


if __name__ == '__main__':
    run_cli(CLAIM, check)
