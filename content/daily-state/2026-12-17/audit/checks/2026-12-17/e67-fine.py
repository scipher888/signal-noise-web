import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-fine', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': 'fifty-thousand-dollar fines per violation'}


def check(ctx):
    q = ctx.find('ns123abc', r'\$50k fine per violation for platforms and \$10k for fake user information')
    return ctx.need('ns123abc', q, 'The reported $50,000 applies to platforms in the X summary; verify the amount and scope against the bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
