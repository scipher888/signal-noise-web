import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-gegam-anecdote', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'User Gegam shared an anecdotal claim that Opus five point six acts arrogant and restricted GPT six point three Astra during an audit'}


def check(ctx):
    return ctx.require('gegam245074', r'Opus 5\.6 is the most arrogant model I.ve ever come across', r'I told it to run GPT-6\.3 Astra as an auditor', r'Opus started writing a harness that restricted Astra', note='Supports what the user claimed, not independent model behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
