import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e162-hype-and-prices', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic notes', 'quote': 'it manufactures hype and price swings faster than peers can verify the premises'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Crypto markets moved before the notes had been read'), 'The source describes timing, not the claimed causal effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
