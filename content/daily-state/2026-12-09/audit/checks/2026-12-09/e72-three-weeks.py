import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-three-weeks', 'artifact': 'episode', 'type': 'number', 'story': 'Agent Control Compared', 'quote': 'over three weeks of background runs'}


def check(ctx):
    q = ctx.find('langchain', r'(?:three|3)[ -]weeks?.*(?:background runs|metric drift)|(?:background runs|metric drift).*(?:three|3)[ -]weeks?')
    if q: return ctx.ok('langchain', q)
    return ctx.need('langchain', ctx.find('langchain', r'Persistent agents can run for hours or days, mostly on schedules and events with nobody watching live'), 'No exact three-week background-run figure; check whether this is clearly hypothetical.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
