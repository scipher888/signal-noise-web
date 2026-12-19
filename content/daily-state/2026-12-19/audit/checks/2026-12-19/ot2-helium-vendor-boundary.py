import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-helium-vendor-boundary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini Helium launch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal coding and efficiency metrics are company-reported')
    if not ctx.art_has(r'(?:Google|DeepMind).{0,40}(?:launched|introduced|announced).{0,40}Gemini Helium|Gemini Helium.{0,65}(?:launch|announcement).{0,50}(?:Google|DeepMind)'):
        return ctx.fail('framing', q, 'Attribute the launch to Google DeepMind.')
    if ctx.art_has(r'internal (?:live )?coding|fewer output tokens|efficiency metrics') and not ctx.art_has(r'(?:Google reports|according to Google|company[- ]reported|vendor[- ]reported).{0,100}(?:coding|output tokens|efficiency)|(?:coding|output tokens|efficiency).{0,100}(?:according to Google|company[- ]reported|vendor[- ]reported)'):
        return ctx.fail('framing', q, 'Identify any covered Google internal coding or efficiency metrics as vendor-reported, separately from the Artificial Analysis figures.')
    return ctx.require('framing', r'internal coding and efficiency metrics are company-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
