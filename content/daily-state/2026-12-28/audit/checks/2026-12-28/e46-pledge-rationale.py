import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-pledge-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'it joined seven other labs and internet companies because AI cryptanalysis is rapidly accelerating encryption risks'}


def check(ctx):
    return ctx.require('gemini', r'the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography', r'such progress prompted a December 2 advisory.*urging an accelerated migration to post-quantum encryption', r'We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition')


if __name__ == '__main__':
    run_cli(CLAIM, check)
