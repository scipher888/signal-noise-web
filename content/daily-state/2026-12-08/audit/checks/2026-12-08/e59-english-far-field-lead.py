import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-english-far-field-lead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cohere Transcribe', 'quote': 'Transcribe 2 leads open models on English benchmarks and noisy far-field audio'}


def check(ctx):
    return ctx.require('cohere', r'highest-ranked open-weight model.*across both English and multilingual evaluation tracks', r'On CHiME-6, natural multi-speaker conversations recorded with distant microphones, Transcribe 2 outperforms every model we evaluated', r'Transcribe 2 takes the top spot on the Far-Field ASR Leaderboard', note='Supported for the cited benchmarks, not every noisy-audio test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
