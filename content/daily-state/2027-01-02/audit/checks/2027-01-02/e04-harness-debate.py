import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-harness-debate', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': 'new disclosures and open-source calls around closed AI harnesses'}


def check(ctx):
    q = ctx.find('closed', r'Anthropic admitted to sending chat, project, and artifact titles')
    return ctx.ok('closed', q) if q and ctx.find('gergelyorosz', r'enterprises serious about security not move to open source ones') else ctx.need('closed', q, 'Need both the disclosure and the call to switch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
