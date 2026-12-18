import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-hai-def', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EmbeddingGemma', 'quote': "the weights ship under Google's HAI-DEF terms of use rather than a permissive open-source license"}


def check(ctx):
    q = ctx.find('embeddinggemma', r'Download the model: Available today.*under the HAI-DEF Terms of Use')
    return ctx.need('embeddinggemma', q, 'The named terms are confirmed; classifying their permissiveness requires the license text.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
