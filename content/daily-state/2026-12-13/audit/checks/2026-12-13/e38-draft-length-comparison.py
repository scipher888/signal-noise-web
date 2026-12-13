import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-draft-length-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': 'shorter drafts such as the twenty-one-page Schanuel preprint compared with earlier multimillion-line Lean dumps'}


def check(ctx):
    return ctx.require('hn', r'its paper is relatively short, 21 pages', r'github\.com/openai/math/blob/main/preprints/Schanuels', r'After RH coming out to 17m lines of lean', note='These are different formats, not a like-for-like proof length comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
