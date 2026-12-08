import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-commercial-test-leads', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cohere Transcribe', 'quote': 'Microsoft and ElevenLabs still lead on some European and code-switching tests'}


def check(ctx):
    q = ctx.find('cohere', r'trails only Microsoft MAI-Transcribe-2 on CS-FLEURS')
    eu = ctx.find('cohere', r'ElevenLabs Scribe v3\s+2\.45\s+2\.96\s+2\.38\s+2\.56\s+1\.81\s+1\.99\s+3\.00\s+Cohere Transcribe 2\s+2\.55')
    if q and eu:
        return ctx.ok('cohere', q, 'The European table also puts ElevenLabs ahead on the six-language average: ' + eu)
    return ctx.need('cohere', q, 'Verify the European leaderboard rows and the intended scope of the comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
