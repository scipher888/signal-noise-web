import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-labs-trim-advice', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Skills', 'quote': 'By September, both OpenAI and Anthropic advised trimming skill instructions back'}


def check(ctx):
    return ctx.require('mollick', r'Early in 2026, both OpenAI and Anthropic were advising people to spell things out in detail in their skills', r'By September, both were advising people to cut instructions back')


if __name__ == '__main__':
    run_cli(CLAIM, check)
