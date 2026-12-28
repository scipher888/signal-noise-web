import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-attacker-advantage', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'restricting defenders while attackers use other models hands attackers an advantage'}


def check(ctx):
    return ctx.require('superalesha2', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage', note='Supports the attributed warning, not an observed outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
