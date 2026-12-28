import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-monday-constitution', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Graczyk oversight clash', 'quote': "Claude's updated Monday constitution"}


def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
