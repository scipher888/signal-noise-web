import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-native-modalities', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude release', 'quote': "noting Claude lacks GPT-6.3 Astra's native audio and image generation"}


def check(ctx):
    q = ctx.find('anthropic2', r'Astra had access to ChatGPT.s image generation model to create assets; Claude had to generate everything entirely with code')
    if q:
        return ctx.fail('anthropic2', q, 'The cited image capability belongs to a separate tool; the review’s audio comparison concerns input and playback evaluation, not native generation.')
    return ctx.need('anthropic2', None, 'Verify native output versus tool access and audio input.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
