import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-model-versions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Google intrusion', 'quote': 'copied code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon'}


def check(ctx):
    return ctx.require('deepmind', r'obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
