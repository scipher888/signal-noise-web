import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-no-native-streaming', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Cohere Transcribe', 'quote': 'the models only process finished audio clips, not live streams'}


def check(ctx):
    return ctx.require('cohere2', r'Live transcription isn.t supported directly by the models.*re-process the clip as it grows longer', note='Each model invocation receives a clip; the recording as a whole need not end.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
