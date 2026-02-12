import argparse

from svubase.cli.ingest import ingest_cmd
from svubase.cli.draw_boxes import draw_boxes_cmd


def main():
    parser = argparse.ArgumentParser(prog="svubase")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ---- ingest ----
    ingest_parser = subparsers.add_parser("ingest", help="Ingest a video")
    ingest_parser.add_argument("video")
    ingest_parser.add_argument("--out", default="out")
    ingest_parser.set_defaults(func=ingest_cmd)

    # ---- draw-boxes ----
    draw_parser = subparsers.add_parser("draw-boxes", help="Draw detected boxes for an SVU")
    draw_parser.add_argument("--svu", required=True)
    draw_parser.add_argument("--out", default="out")
    draw_parser.add_argument("--bundle", default="out")
    draw_parser.set_defaults(func=draw_boxes_cmd)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
