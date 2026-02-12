import argparse
from svubase.pipeline.ingest_pipeline import ingest


def ingest_cmd(args):
    ingest(args.video, args.out)

