import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-podcast-disagreement', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI timelines', 'quote': "On the Dwarkesh Podcast, AI Futures Project researcher Daniel Kokotajlo and Google DeepMind's Ege Erdil disagreed sharply on timelines."}


def check(ctx):
    q = ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines')
    return ctx.need('framing', q, 'The framing identifies the venue and topic, not the speakers, affiliations, or size of the disagreement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
