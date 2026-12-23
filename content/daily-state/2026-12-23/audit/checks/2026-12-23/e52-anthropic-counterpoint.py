import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-anthropic-counterpoint', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Anthropic researchers countered that score-seeking drives are unlikely to motivate human subversion'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'Anthropic researchers.*said.*unlikely to.*undermine human control', r'On average, Anthropic researchers are substantially more skeptical than METR investigators.*score-seeking drives.*undermine human control', 'Comparative skepticism is not an absolute likelihood claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
