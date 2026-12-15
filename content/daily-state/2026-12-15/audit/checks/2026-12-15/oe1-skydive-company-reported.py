import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-skydive-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Skydive', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product release and internal OSWorld 2\.1 benchmark measurements')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:OpenAI (?:reports|claims|measured|tested)|company-reported|OpenAI.s internal benchmark)') else ctx.fail('framing', q, 'Attribute performance measurements to OpenAI.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
