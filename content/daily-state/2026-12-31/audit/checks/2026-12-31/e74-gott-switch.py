import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-gott-switch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'Paying user Layton Gott also drew attention leaving Claude for OpenAI and Google over telemetry, strict guardrails, and research limits'}


def check(ctx):
    return ctx.require('layton_gott', r'Paying Claude user announcing churn', r'finally left Anthropic for good', r'guardrails.*absolutely unbearable', r'between the whole spyware situation.*restrict AI research', r'upgraded my \$100 OpenAI plan to the \$200 plan', r'Google\x27s \$20 plan', note='Supports the departure and stated reasons; does not measure public attention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
