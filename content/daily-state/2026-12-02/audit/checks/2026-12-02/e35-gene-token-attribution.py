import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-gene-token-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'CellGemma', 'quote': 'DeepMind added nearly twenty thousand dedicated human gene tokens'}


def check(ctx):
    q = ctx.find('deepmind', r'extends the base tokenizer with 20K human protein-coding gene symbols')
    a = ctx.find('deepmind', r'Authors:\s*Google DeepMind')
    return ctx.need('deepmind', q or a, 'The model card attributes the extension to DeepMind but gives a rounded 20K, not a verified count below 20,000.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
