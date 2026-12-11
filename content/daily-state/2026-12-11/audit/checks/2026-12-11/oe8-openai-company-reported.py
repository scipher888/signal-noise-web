import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-openai-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI cryo-EM benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported benchmark with Ligo Biosciences; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:OpenAI|Ligo|Astra|CryoAnalysisBench)[\s\S]{0,180}company-reported (?:preprint|benchmark|results)|company-reported (?:OpenAI|cryo-EM|CryoAnalysisBench)') else ctx.fail('framing', q, 'Identify the OpenAI benchmark as company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
