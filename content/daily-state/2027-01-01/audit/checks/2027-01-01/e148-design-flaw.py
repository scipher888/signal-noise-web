import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e148-design-flaw', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI telemetry', 'quote': 'Fixing a bypassed opt-out switch treats the symptom, not the design flaw.'}


def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'This incident illustrates a broader architectural concern'), 'Editorial engineering assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
