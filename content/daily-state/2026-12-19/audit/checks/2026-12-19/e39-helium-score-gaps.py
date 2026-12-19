import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-helium-score-gaps', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': 'beating Hydrogen by five and GPT-6.2 Sol by one'}


def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55.*5 points ahead of Hydrogen \(xhigh, 50\), 1 point ahead of GPT-6\.2 Sol \(max, 54\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
