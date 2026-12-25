import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-critics-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'Critics counter that publishing unreviewed proofs with pull requests and issues disabled shifts verification labor onto outside experts, moves markets prematurely, and invites definition and attribution disputes'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'The editorial notes verification concerns but does not identify critics making all these assertions or establish market causation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
