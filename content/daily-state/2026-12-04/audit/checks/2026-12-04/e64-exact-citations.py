import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-exact-citations', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'cite exact passages from PubMed or local care guidelines so providers can check every claim'}


def check(ctx):
    q = ctx.find('medgemma', r'anchor answers in supplied references, like institutional guidelines or biomedical literature, and cite passages')
    return ctx.fail('medgemma', q, 'The source describes supplied references, not a PubMed integration or guaranteed citation coverage for every claim.') if q else ctx.need('medgemma', None, 'Verify source types and citation coverage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
