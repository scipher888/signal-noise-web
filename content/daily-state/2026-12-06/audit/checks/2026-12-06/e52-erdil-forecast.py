import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-erdil-forecast', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI timelines', 'quote': 'Erdil puts that near-term software singularity at ten to twenty percent and expects full automation to take fifteen to twenty years.'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'Verify Erdil’s event definition, probability range, and time to full automation in the transcript.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
