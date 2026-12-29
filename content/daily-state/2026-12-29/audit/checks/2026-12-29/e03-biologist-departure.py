import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-biologist-departure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'a biologist leaving Claude over safety blocks and a patent filing'}


def check(ctx):
    return ctx.require('steinegger', r'biologist at Seoul National University.*stop using Claude.*because its safety filters', r'used Foldseek in its work on FRIDGE.*filed a patent application', note='Supports departure over safety filters and a related filing as separate facts; it does not establish the filing as a cause of departure.') if not ctx.art_has(r'leaving Claude over safety blocks and a patent filing') else ctx.fail('steinegger', ctx.find('steinegger', r'biologist at Seoul National University.*because its safety filters'), 'The source cites safety filters as the reason for leaving, not the filing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
