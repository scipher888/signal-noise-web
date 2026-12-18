import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-multimodal-size', 'artifact': 'episode', 'type': 'number', 'story': 'EmbeddingGemma', 'quote': 'compressing multimodal retrieval below two hundred megabytes so clinics can search charts and scans offline'}


def check(ctx):
    q = ctx.find('embeddinggemma', r'880 MB for text and images, and compressed on-device versions starting under 200 MB via LiteRT-LM')
    return ctx.fail('embeddinggemma', q, 'The sub-200 MB starting size is not assigned to the combined chart-and-image configuration.') if q else ctx.need('embeddinggemma', None, 'Need the compressed size of the joint text-and-image configuration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
