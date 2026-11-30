import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-growing-log', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'Ordinarily, coding agents dump every file read and shell result into one growing log'}


def check(ctx):
    return ctx.require('bottega', r'Most agents\s+make that context the agent.s memory', r'Everything the agent did and saw piles\s+up in one conversation', note='README characterization of the usual design, not a survey.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
