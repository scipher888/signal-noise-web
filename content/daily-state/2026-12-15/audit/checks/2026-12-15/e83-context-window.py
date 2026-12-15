import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-context-window', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'a one-million-token context window'}


def check(ctx):
    return ctx.require('framing', r'OpenRouter.*(?:1,000,000|1M|one million)[ -]token context', note='The framing mentions context length without stating it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
