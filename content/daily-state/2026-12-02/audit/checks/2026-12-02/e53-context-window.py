import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-context-window', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'a one-million-token context window'}


def check(ctx):
    return ctx.require('amazon', r'\b1M\s+Context window in tokens', note='Context length, not the 128K maximum output length.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
