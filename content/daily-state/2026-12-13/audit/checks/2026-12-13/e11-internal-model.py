import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-internal-model', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'Produced by an unreleased internal model'}


def check(ctx):
    return ctx.require('openai2', r'manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model', r'vast majority of results were obtained.*using an unreleased internal OpenAI model', note='The README distinguishes the model attribution from the standard procedure, which had exceptions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
