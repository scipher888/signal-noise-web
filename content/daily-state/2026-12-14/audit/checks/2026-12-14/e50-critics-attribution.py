import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-critics-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': "Critics on X argue Amodei's televised denial clashes with Anthropic's internal deployment pause and say silently editing a model's memory breaks trust"}


def check(ctx):
    return ctx.require('superalesha', r'(?:denial|says "No").*pause on further internal deployment', r'silent.*memory.*break.*trust')


if __name__ == '__main__':
    run_cli(CLAIM, check)
