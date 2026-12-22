import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-nanogpt-speed', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'an X post quoting the system card cited ninety-four point six three percent faster NanoGPT training on one H100'}


def check(ctx):
    return ctx.support_or_contradict('kimmonismus', r'94\.63% faster.{0,50}NanoGPT', r'GPT-Ada reduced training time by 94\.63% on average relative to the baseline', 'A 94.63% reduction in elapsed time is not a 94.63% increase in speed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
