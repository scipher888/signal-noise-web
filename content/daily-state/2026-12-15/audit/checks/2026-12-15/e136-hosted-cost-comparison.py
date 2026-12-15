import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-hosted-cost-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'closed GPT-6.2 Sol nearly matches its three-dollar bug-fixing cost on hosted APIs'}


def check(ctx):
    q = ctx.find('pawelhuryn', r'GPT-6\.2 Sol \(xhigh\): 49 for \$3\.89\b')
    return ctx.need('pawelhuryn', q, 'The table supports the cost comparison with Flash at $3.25, but does not specify the hosted-API setup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
