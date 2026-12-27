import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-millenarian-sect', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Teortaxes blasted Anthropic as a millenarian sect seeking a monopoly under Constitutional Claude'}


def check(ctx):
    return ctx.require('teortaxestex', r'Anthropic is an insular millenarian sect', r'in practice ran by Constitutional Claude', r'capitalize on your near-monopoly on dangerous power', note='Supports an attributed polemic, not a finding about Anthropic’s motives.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
