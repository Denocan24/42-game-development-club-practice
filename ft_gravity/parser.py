from argparse import ArgumentParser

def build_parser() -> ArgumentParser:
    parser = ArgumentParser()

    parser.add_argument("initial_height", type=float, default=100.0, nargs="?")

    parser.add_argument("gravity", type=float, default=9.8, nargs="?")

    parser.add_argument("restitution", type=float, default=0.7, nargs="?")

    parser.add_argument("dt", type=float, default=0.1, nargs="?")
    
    parser.add_argument("stop_threshold", type=float, default=0.1, nargs="?")

    return parser