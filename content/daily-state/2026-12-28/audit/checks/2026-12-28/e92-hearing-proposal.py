import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-hearing-proposal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': "Miles Brundage argued one staffer's tweets distract from holding public hearings with labs and evaluators like METR, Apollo, and Redwood"}


def check(ctx):
    return ctx.require('miles_brundage', r'Some random Ant.s tweets are not in the top 1000 criticisms of Anthropic', r'have a public hearing w them, ppl from other companies, and METR/Apollo/Redwood')


if __name__ == '__main__':
    run_cli(CLAIM, check)
