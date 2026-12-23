import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-subversion-likelihood', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'unlikely to motivate human subversion'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'score-seeking drives.*unlikely to.*undermine human control', r'On average, Anthropic researchers are substantially more skeptical than METR investigators.*score-seeking drives.*undermine human control', 'The report gives relative skepticism about serious attempts, not an absolute probability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
