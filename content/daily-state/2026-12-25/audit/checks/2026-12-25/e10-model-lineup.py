import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-model-lineup', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'DeepMind tested four Gemini four variants, Neon, Carbon, Helium, and Hydrogen, against Claude Opus five point five and GPT-6 Astra'}


def check(ctx):
    return ctx.require('gemini42', r'We evaluated four Gemini 4 models \(Neon, Carbon, Helium, and Hydrogen\) alongside Claude Opus 5\.5 and GPT-6 Astra')


if __name__ == '__main__':
    run_cli(CLAIM, check)
