import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-token-ratio-overstatement', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'a verbose model burns four times the tokens for negligible gain'}


def check(ctx):
    return ctx.support_or_contradict('claude', r'Fable.*(?:4×|four times) (?:as many|the) tokens', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', 'The source quantifies cost, not the raw token ratio; “negligible” is also a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
