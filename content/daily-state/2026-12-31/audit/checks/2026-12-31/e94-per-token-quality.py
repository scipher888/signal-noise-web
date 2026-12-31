import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-per-token-quality', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': 'OpenAI and Anthropic models remain stronger per token for security work'}


def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s frontier models are still the best models for cybersecurity')
    return ctx.fail('ramp', q, 'The article states a qualitative advantage, not a measured per-token advantage; the scan annotation is not benchmark data.') if q else ctx.need('ramp', None, 'Underlying comparison not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
