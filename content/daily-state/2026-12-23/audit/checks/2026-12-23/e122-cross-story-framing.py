import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-cross-story-framing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'Whether facing closed scientific models, silent reasoning inside agent swarms, preemptive patents, or self-assessed safety gates'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Anthropic pitches Claude dark-matter science amid biology patent and cancellation backlash'), 'The synthesis mixes documented findings and an attributed patent allegation; review their treatment in context.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
