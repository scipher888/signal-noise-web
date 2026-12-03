import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-news-account', 'artifact': 'episode', 'type': 'attribution', 'story': 'Reaction on X', 'quote': 'a news account falsely claimed Anthropic had cracked encryption'}


def check(ctx):
    return ctx.require('binji_x', r'a news account posted that Anthropic had "cracked" encryption, which it hadn.t', note='This supports the account as relayed by binji, not an independent verification of the news post.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
