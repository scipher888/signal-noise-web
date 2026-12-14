import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-interview-clash', 'artifact': 'episode', 'type': 'comparison', 'story': 'Amodei and Model 7', 'quote': "a clash between Dario Amodei's televised 60 Minutes interview and Anthropic's Model 7 disclosures"}


def check(ctx):
    return ctx.require('framing', r'Dario Amodei.s 60 Minutes claims collide with Anthropic.s Model 7 risk disclosures')


if __name__ == '__main__':
    run_cli(CLAIM, check)
