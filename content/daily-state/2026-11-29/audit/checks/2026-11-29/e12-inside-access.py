import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-inside-access', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'METR had inside access to measure how fast AI research and development at Anthropic was accelerating in October'}


def check(ctx):
    return ctx.require('uk', r'Anthropic gives METR inside access to audit its AI models and safety practices', r'METR.s November 5 report on how fast AI research and development at Anthropic was accelerating in October')


if __name__ == '__main__':
    run_cli(CLAIM, check)
