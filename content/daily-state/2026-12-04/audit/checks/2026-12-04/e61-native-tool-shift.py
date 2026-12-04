import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-native-tool-shift', 'artifact': 'episode', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'version two shifts from simple question-answering to native tool calling'}


def check(ctx):
    return ctx.require('medgemma', r'moves beyond MedGemma 1 and 1\.5.s simple question-answering', r'MedGemma 2 brings native tool calling')


if __name__ == '__main__':
    run_cli(CLAIM, check)
