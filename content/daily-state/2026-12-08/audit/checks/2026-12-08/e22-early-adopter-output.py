import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-early-adopter-output', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'the early adopters who sought out coding agents on their own did publish more papers and scored higher on quality'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'early adopters.*published more papers.*scored higher.*quality', r'Early adopters both started more empirical projects and submitted or posted more papers', 'Submissions and public postings are not necessarily publications. Higher automated quality scores are separately supported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
