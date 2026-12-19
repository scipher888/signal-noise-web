import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-google-internal-metrics', 'artifact': 'episode', 'type': 'objection', 'story': 'Gemini Helium', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal coding and efficiency metrics are company-reported')
    if not ctx.art_has(r'(?s)(?:Google(?: DeepMind)?|company[- ]reported|vendor[- ]reported).{0,150}(?:internal (?:live )?coding|fewer output tokens|efficiency metrics)|(?:fewer output tokens|internal coding|efficiency metrics).{0,100}(?:according to Google|company[- ]reported|vendor[- ]reported)'):
        return ctx.fail('framing', q, 'Identify Google’s internal coding and efficiency metrics as vendor-reported; a security caveat alone is insufficient.')
    return ctx.require('framing', r'internal coding and efficiency metrics are company-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
