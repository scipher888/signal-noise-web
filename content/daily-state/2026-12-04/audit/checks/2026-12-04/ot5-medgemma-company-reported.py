import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-medgemma-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'MedGemma 2', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official Google Research technical companion post reporting company-run clinical tool-use benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'in Google.s (?:own )?(?:evaluations|benchmarks|tests)|Google[- ]run (?:tests|benchmarks)|Google (?:reports|reported)[^.!?]{0,160}(?:31|F1)|(?:31|F1)[^.!?]{0,100}(?:company[- ]reported|in Google.s (?:tests|benchmarks))') else ctx.fail('framing', q, 'Identify the MedGemma performance claim as a company benchmark.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
