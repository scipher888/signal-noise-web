import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-nano-english-api', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cohere Transcribe', 'quote': 'edges out commercial APIs like ElevenLabs Scribe version three in English'}


def check(ctx):
    return ctx.require('cohere', r'Transcribe 2 Nano also manages to outperform commercial APIs including ElevenLabs Scribe v3.*on English, with a WER of 5\.22%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
