import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-audited-traces', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'after reading agent traces across DeepSWE, OSWorld, RTEB, NVIDIA Open-SWE, and GDPx'}


def check(ctx):
    return ctx.require('gpt63', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)', r'All examples use publicly released traces except RTEB, where we evaluated Qwen3-Embedding-8B against the public Hugging Face datasets')


if __name__ == '__main__':
    run_cli(CLAIM, check)
