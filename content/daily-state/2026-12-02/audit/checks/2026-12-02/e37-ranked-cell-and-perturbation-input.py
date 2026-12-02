import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-ranked-cell-and-perturbation-input', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'turning each cell into an ordered gene sentence paired with drug structures or protein networks'}


def check(ctx):
    q = ctx.find('deepmind', r'the baseline cell, as a ranked list of its top 1,000 expressed genes')
    r = ctx.find('deepmind', r'drug name, SMILES and concentration for small molecules')
    s = ctx.find('deepmind', r'Gene knockdown: followed by that gene.s knowledge-graph sentence')
    if s:
        return ctx.fail('deepmind', s, 'The documented genetic input is a knowledge-graph sentence, not a protein network supplied as input.')
    return ctx.need('deepmind', q or r, 'Verify the claimed protein-network input; the ranked cell and drug-structure inputs do not establish it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
