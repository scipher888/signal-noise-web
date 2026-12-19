import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-ars-distinction', 'artifact': 'episode', 'type': 'objection', 'story': 'Gemini Helium', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent technology reporting on Google.s launch claims and naming shift')
    if not ctx.art_has(r'Ars Technica.{0,90}(?:Whitwam|report(?:s|ed|ing))|Ryan Whitwam.{0,50}(?:of|at|for) Ars Technica'):
        return ctx.fail('framing', q, 'Distinguish Ars Technica’s reporting from Google’s launch claims when discussing the naming shift.')
    return ctx.require('framing', r'Independent technology reporting on Google.s launch claims and naming shift')


if __name__ == '__main__':
    run_cli(CLAIM, check)
