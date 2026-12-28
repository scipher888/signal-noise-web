import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-teardown-timing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'after reverse engineers from LiteLoaderCC published a teardown'}


def check(ctx):
    return ctx.require('claude2', r'Anthropic has shut off an encrypted device-inspection test.*after reverse-engineers uncovered', r'developers behind the open-source LiteLoaderCC project published a technical teardown')


if __name__ == '__main__':
    run_cli(CLAIM, check)
