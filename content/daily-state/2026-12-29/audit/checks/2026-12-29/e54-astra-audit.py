import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-astra-audit', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'restricted GPT six point three Astra during an audit'}


def check(ctx):
    return ctx.require('gegam245074', r'I told it to run GPT-6\.3 Astra as an auditor', r'Opus started writing a harness that restricted Astra', note='Supports this as Gegam’s anecdote only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
