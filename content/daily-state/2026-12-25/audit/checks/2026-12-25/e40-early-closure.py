import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-early-closure', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'because Neon closed simulated interviews early'}


def check(ctx):
    return ctx.require('gemini4', r'premature closure cut follow-up questioning short on Gemini 4 Neon', r'This gap accounted for peak-effort Neon’s sole loss to Opus 5\.5 and offset a 4\.3-point mean lead', r'Neon and Gemini 4 Hydrogen closed simulated AMIE Multimodal interviews early')


if __name__ == '__main__':
    run_cli(CLAIM, check)
