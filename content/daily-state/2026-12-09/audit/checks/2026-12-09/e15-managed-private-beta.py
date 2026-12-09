import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-managed-private-beta', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'private beta in Claude Managed Agents'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'a private beta in Claude Managed Agents', r'a public beta in Claude Managed Agents', 'Check the beta tier for Claude Managed Agents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
