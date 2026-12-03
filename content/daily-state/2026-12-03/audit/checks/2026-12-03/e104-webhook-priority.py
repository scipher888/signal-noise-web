import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-webhook-priority', 'artifact': 'episode', 'type': 'opinion', 'story': 'Migration priorities', 'quote': 'teams should track vendors for ML-DSA rather than breaking webhooks prematurely'}


def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Adopt ML-DSA \(FIPS 204\) as vendors ship it'), 'The advice is documented, but applicability to a particular team requires judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
