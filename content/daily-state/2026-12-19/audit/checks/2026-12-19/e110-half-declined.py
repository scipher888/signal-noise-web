import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-half-declined', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'Refusing half of general knowledge questions'}


def check(ctx):
    return ctx.support_or_contradict('artificialanlys2', r'declines to answer (?:50|51)% of general knowledge questions across workloads', r'It declines to answer 51% of questions, up from 5% for Muse Glimmer', 'About half is supported on AA-Omniscience only; the claim generalizes the rate beyond that benchmark.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
