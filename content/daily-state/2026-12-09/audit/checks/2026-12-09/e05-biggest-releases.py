import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-biggest-releases', 'artifact': 'episode', 'type': 'comparison', 'story': 'Shared AI Agents', 'quote': "Yesterday's two biggest releases"}


def check(ctx):
    return ctx.need(None, None, 'Biggest is an editorial ranking without a defined metric or comparison set.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
