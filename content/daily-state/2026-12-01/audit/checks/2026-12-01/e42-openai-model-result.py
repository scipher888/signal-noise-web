import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-openai-model-result', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Skills', 'quote': 'OpenAI found newer specialized models gained less from the same files'}


def check(ctx):
    return ctx.require('mollick', r'when OpenAI gave two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less', note='This comparison was between generations of one specialized model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
