import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-tokenization-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'Instead of letting a general tokenizer chop unfamiliar gene names into subword pieces, DeepMind added nearly twenty thousand dedicated human gene tokens'}


def check(ctx):
    q = ctx.find('deepmind', r'extends the base tokenizer with 20K human protein-coding gene symbols')
    s = ctx.find('deepmind', r'Each gene is encoded as a single token instead of being split into subword pieces')
    return ctx.need('deepmind', q or s, 'The tokenization contrast is supported for the added symbols, but the rounded 20K does not establish a count just below 20,000.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
