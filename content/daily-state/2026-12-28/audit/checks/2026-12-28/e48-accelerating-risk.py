import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-accelerating-risk', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'AI cryptanalysis is rapidly accelerating encryption risks'}


def check(ctx):
    return ctx.require('gemini', r'the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography', note='This is DeepMind’s assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
