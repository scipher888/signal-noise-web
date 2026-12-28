import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-zerohedge-context', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': "ZeroHedge noted Anthropic's Monday constitution and CEO Dario Amodei's November warning against turning governance over to AI alongside a past Pentagon dispute over mass surveillance and autonomous targeting even as Anthropic allowed weapons-design use"}


def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution', r'CEO Dario Amodei fired off a lengthy rebuttal', r'I think turning over governance to AI is a terrible idea', r'Pentagon.*a fight over mass domestic surveillance and fully autonomous weapons', r'Anthropic had already agreed to let the military use Claude to design more effective weapons', note='The scan identifies the rebuttal as November; the article dates it roughly a month before December 27.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
