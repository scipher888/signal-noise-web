import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-residual-versus-background', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'Rather than wasting capacity predicting thousands of steady background genes, CellGemma only ranks the genes that shift up or down from a dataset average'}


def check(ctx):
    q = ctx.find('deepmind', r'Rather than predicting the full response, CellGemma predicts the residual from a mean-shift baseline')
    if q:
        return ctx.fail('deepmind', q, 'The source contrasts the full response with residuals from a mean-shift prediction; it does not say that thousands of steady genes were wasting capacity or that the baseline is raw average expression.')
    return ctx.need('deepmind', None, 'Verify the baseline and the claimed avoided predictions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
