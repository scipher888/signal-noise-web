import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-audit-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'audits flagged misquoted counts, a twenty-point-seven-point drug forecast overshoot, and an omitted lithium restart step'}


def check(ctx):
    return ctx.require('gemini4', r'misquoted read counts and dates in genomics narratives, a 20\.7-point viability overshoot across assays in MelanomaBox, and a dropped lithium-resumption step in Abridge')


if __name__ == '__main__':
    run_cli(CLAIM, check)
