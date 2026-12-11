import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-transcript-consent', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic public survey', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-conducted survey report and consented transcript release')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:consented|opt-in) (?:public )?transcripts|transcripts[^.!?]{0,100}(?:with permission|gave (?:us )?permission|consented|opted in)') else ctx.fail('framing', q, 'Say that the public transcript release was consented.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
