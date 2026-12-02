import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-cell-response-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'Rather than holding conversations, CellGemma predicts how human cells react to drugs, gene edits, and immune signals before scientists run wet-lab experiments'}


def check(ctx):
    return ctx.require('deepmind', r'CellGemma is a non-conversational model', r'fine-tuned on 10 public perturbation datasets spanning small-molecule treatments, single and combinatorial CRISPR perturbations, cytokines', r'prioritize lead compounds prior to in vitro testing', note='The model predicts gene-expression responses, not every kind of cellular response.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
