import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-range-provenance', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini Titanium launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal Google/Mandiant/Wiz partner evaluations')
    return ctx.ok('framing', q) if ctx.art_has(r'test[- ]range (?:figure|result)s?[^.!?]{0,60}company[- ]reported|internal (?:Google|partner|range) (?:tests|evaluations)') else ctx.fail('framing', q, 'Identify the referenced range figures as company or partner results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
