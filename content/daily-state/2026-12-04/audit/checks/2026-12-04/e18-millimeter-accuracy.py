import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-millimeter-accuracy', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'with millimeter-scale accuracy'}


def check(ctx):
    q = ctx.find('mistral', r'In our evaluations, the model predicts structural deformation with millimeter-scale accuracy')
    if not q:
        return ctx.need('mistral', None, 'Verify what the accuracy applies to.')
    if not ctx.art_has(r'(?:in Mistral.s (?:tests|evaluations)|Mistral (?:reports|says|found)|company[- ](?:run|reported) tests)[^.?!]{0,180}millimeter[- ]scale|millimeter[- ]scale[^.?!]{0,180}(?:in Mistral.s (?:tests|evaluations)|in company tests)'):
        return ctx.fail('mistral', q, 'The accuracy is a company evaluation result, not an unqualified guarantee.')
    return ctx.ok('mistral', q, 'Reported accuracy applies to structural deformation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
