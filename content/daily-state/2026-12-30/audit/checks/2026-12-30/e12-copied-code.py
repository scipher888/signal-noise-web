import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-copied-code', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'the intruder copied code from versions of two widely available models, Gemini four Hydrogen and Gemini four Carbon'}


def check(ctx):
    return ctx.require('deepmind', r'The attacker exploited.*to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
