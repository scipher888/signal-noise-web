import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-oversight-synthesis', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI safety oversight', 'quote': 'Oversight fails from both ends when secrecy hides what evaluators found and soft benchmarks flatter how monitors perform'}


def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'a low miss rate could give false confidence'), 'This is an editorial synthesis of the two stories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
