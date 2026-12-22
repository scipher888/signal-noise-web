import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-endorsements', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'drawing endorsements from AMD, Epic Games, Shopify, Unity, Higgsfield, and Diode Computers'}


def check(ctx):
    q = ctx.find('openai2', r'Felix Thé.{0,100}Unity')
    if q and all(ctx.find('openai', p) for p in (r'Alex Starr.{0,80}AMD', r'Daniel Vogel.{0,80}Epic Games', r'Tom Pritchard.{0,80}Shopify', r'Axultan Alimkulov.{0,80}Higgsfield', r'Davide Asnaghi.{0,80}Diode Computers')):
        return ctx.ok('openai2', q, 'Unity is quoted in the game-development article; the other five appear in Voyager testimonials.')
    return ctx.need('openai2', q, 'Verify each testimonial and distinguish support for the technology from support for the access policy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
