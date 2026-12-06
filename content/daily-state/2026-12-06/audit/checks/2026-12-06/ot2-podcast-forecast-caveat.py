import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-podcast-forecast-caveat', 'artifact': 'takeaways', 'type': 'objection', 'story': 'AI takeoff and treaties', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:Kokotajlo|Erdil|Dwarkesh|timelines).{0,450}(?:unverified (?:forecasts|predictions|estimates|opinions)|(?:speculative|subjective) (?:forecasts|predictions|estimates)|(?:forecasts|predictions|estimates).{0,60}not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Label the timeline probabilities as speculative or unverified forecasts.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
