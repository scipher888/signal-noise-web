import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-clash-judgment', 'artifact': 'episode', 'type': 'comparison', 'story': 'Amodei and Model 7', 'quote': "Amodei's televised denial clashes with Anthropic's internal deployment pause"}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'still paused on further internal deployment'), 'Whether a pause in expanding internal rollout contradicts an answer about release is interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
