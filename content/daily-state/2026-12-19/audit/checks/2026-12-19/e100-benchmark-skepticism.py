import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-benchmark-skepticism', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Live-1.2', 'quote': "OpenAI's self-run benchmarks deserve skepticism until independent labs test them"}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'We ran additional evaluations to fill gaps'), 'The appropriate level of skepticism is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
