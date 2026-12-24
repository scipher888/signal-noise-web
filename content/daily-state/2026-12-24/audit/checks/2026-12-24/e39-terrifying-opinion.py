import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-terrifying-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Ada showcase', 'quote': 'terrifying'}


def check(ctx):
    return ctx.need('mr_salio', ctx.find('mr_salio', r'GPT-Ada Is actually terifying'), 'Subjective reaction, not a factual property.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
