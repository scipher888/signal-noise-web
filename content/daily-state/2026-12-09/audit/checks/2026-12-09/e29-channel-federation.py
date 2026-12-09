import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-channel-federation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'In Claude Tag, administrators can even use federated access to choose which specific Slack channels are allowed to reach an external system.'}


def check(ctx):
    return ctx.require('anthropic', r'In Claude Tag, admins use federated agent access to choose which Slack channels can reach a system')


if __name__ == '__main__':
    run_cli(CLAIM, check)
